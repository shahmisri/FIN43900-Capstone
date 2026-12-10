import unittest
from datetime import date

import pandas as pd

from integration import committee_decision_gate
from portfolio import (
    PORTFOLIOS,
    evaluate_calendar_year_loss_limit,
    evaluate_cpi_plus_four_objective,
    historical_metrics,
    historical_portfolio_metrics,
    mandate_checks,
    mandate_status,
    max_drawdown,
    monthly_rebalanced_portfolio_metrics,
)


def prices_from_returns(index: pd.DatetimeIndex, returns: pd.DataFrame) -> pd.DataFrame:
    initial = pd.DataFrame(100.0, index=[index[0] - pd.offsets.MonthEnd()], columns=returns.columns)
    levels = (1.0 + returns).cumprod().mul(100.0).set_axis(index)
    return pd.concat([initial, levels]).sort_index()


class AnnualRebalancingTests(unittest.TestCase):
    def test_first_month_drawdown_preserves_starting_wealth(self) -> None:
        monthly = pd.Series([-0.10, 0.00], index=pd.to_datetime(["2023-01-31", "2023-02-28"]))
        self.assertAlmostEqual(max_drawdown(monthly), -0.10, places=12)

    def test_annual_rebalancing_uses_calendar_year_dates(self) -> None:
        index = pd.to_datetime([
            "2023-01-31", "2023-02-28", "2024-01-31", "2024-02-29"
        ])
        returns = pd.DataFrame(
            {
                "BIL": [0.10, 0.10, -0.10, -0.10],
                "IEF": [-0.10, -0.10, 0.10, 0.10],
                "LQD": [0.00, 0.00, 0.00, 0.00],
                "VT": [0.00, 0.00, 0.00, 0.00],
            },
            index=index,
        )
        history = historical_metrics(prices_from_returns(index, returns))
        weights = (0.50, 0.50, 0.00, 0.00)

        annual = historical_portfolio_metrics(weights, history)
        monthly = monthly_rebalanced_portfolio_metrics(weights, history)

        self.assertEqual(annual["rebalance_dates"], ["2023-01-31", "2024-01-31"])
        self.assertAlmostEqual(monthly["annualized_arithmetic_return"], 0.00, places=12)
        self.assertAlmostEqual(annual["annualized_arithmetic_return"], 0.06, places=12)

    def test_constant_assets_annual_rebalance_matches_monthly_rebalance(self) -> None:
        index = pd.to_datetime(["2023-01-31", "2023-02-28", "2024-01-31", "2024-02-29"])
        returns = pd.DataFrame(
            {
                "BIL": [0.01, 0.02, 0.01, 0.02],
                "IEF": [0.01, 0.02, 0.01, 0.02],
                "LQD": [0.01, 0.02, 0.01, 0.02],
                "VT": [0.01, 0.02, 0.01, 0.02],
            },
            index=index,
        )
        history = historical_metrics(prices_from_returns(index, returns))
        weights = (0.10, 0.10, 0.20, 0.60)

        annual = historical_portfolio_metrics(weights, history)
        monthly = monthly_rebalanced_portfolio_metrics(weights, history)
        self.assertAlmostEqual(
            annual["annualized_arithmetic_return"],
            monthly["annualized_arithmetic_return"],
            places=12,
        )


class DynamicMandateTests(unittest.TestCase):
    def test_cpi_objective_pass_fixture(self) -> None:
        inflation = [0.02] * 5
        portfolio = [0.07, 0.08, 0.09, 0.10, 0.11]
        result = evaluate_cpi_plus_four_objective(inflation, portfolio, 0.005)
        self.assertEqual(result["Result"], "PASS")

    def test_cpi_objective_fail_fixture(self) -> None:
        inflation = [0.05] * 5
        portfolio = [0.04, 0.04, 0.04, 0.04, 0.04]
        result = evaluate_cpi_plus_four_objective(inflation, portfolio, 0.005)
        self.assertEqual(result["Result"], "FAIL")

    def test_cpi_objective_unknown_without_cost_or_full_window(self) -> None:
        self.assertEqual(
            evaluate_cpi_plus_four_objective([0.02] * 5, [0.08] * 5, None)["Result"],
            "UNKNOWN",
        )
        self.assertEqual(
            evaluate_cpi_plus_four_objective([0.02] * 4, [0.08] * 4, 0.0)["Result"],
            "UNKNOWN",
        )

    def test_calendar_loss_pass_fixture(self) -> None:
        returns = pd.Series([-0.05, 0.02], index=[2023, 2024])
        result = evaluate_calendar_year_loss_limit(returns, -0.10)
        self.assertEqual(result["Result"], "PASS")

    def test_calendar_loss_fail_fixture(self) -> None:
        returns = pd.Series([-0.12, 0.02], index=[2023, 2024])
        result = evaluate_calendar_year_loss_limit(returns, -0.10)
        self.assertEqual(result["Result"], "FAIL")

    def test_calendar_loss_unknown_without_threshold_or_data(self) -> None:
        self.assertEqual(
            evaluate_calendar_year_loss_limit(pd.Series([0.02], index=[2024]), None)["Result"],
            "UNKNOWN",
        )
        self.assertEqual(
            evaluate_calendar_year_loss_limit(pd.Series(dtype=float), -0.10)["Result"],
            "UNKNOWN",
        )

    def test_mandate_checks_respond_to_verified_synthetic_evidence(self) -> None:
        weights = PORTFOLIOS["Constrained candidate"]
        inflation = [0.02] * 5
        portfolio_returns = [0.07, 0.08, 0.09, 0.10, 0.11]
        calendar_returns = pd.Series([-0.05, 0.02], index=[2023, 2024])

        checks = mandate_checks(
            weights,
            expected_return=0.0658,
            cpi_portfolio_annual_returns=portfolio_returns,
            inflation_annual_rates=inflation,
            annual_cost_rate=0.005,
            calendar_year_portfolio_returns=calendar_returns,
            calendar_year_loss_threshold=-0.10,
            redeemable_share=0.95,
            largest_company_share=0.07,
            annual_turnover=0.20,
        )
        status = mandate_status(checks)
        self.assertEqual(status, "PASS")

        gate = committee_decision_gate(status, "CALCULATED", "INCOMPLETE")
        self.assertIn("REVISE", gate["system_verdict"])

    def test_missing_actual_mandate_evidence_remains_unknown(self) -> None:
        weights = PORTFOLIOS["Constrained candidate"]
        checks = mandate_checks(weights, expected_return=0.0658)
        self.assertEqual(mandate_status(checks), "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
