from datetime import date
from pathlib import Path
import unittest

from corporate import (
    REFERENCE_RESULTS,
    base_inputs,
    comparable_valuation,
    run_model,
    value_per_share,
)
from integration import (
    MSFTWeightEvidence,
    committee_decision_gate,
    effective_msft_exposure,
    load_msft_holding_evidence,
    manual_price_shock_scenario,
    valuation_convergence_scenario,
)
from portfolio import (
    MANDATE,
    PORTFOLIOS,
    mandate_checks,
    mandate_status,
    portfolio_metrics,
)


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE_PATH = ROOT / "data" / "vt_holdings.json"
EVIDENCE_CUTOFF = date(2026, 12, 7)
ROUNDING_TOLERANCE_USD = 0.005
ROUNDING_TOLERANCE_PERCENTAGE_POINTS = 0.005


class BaselineKnownAnswerTests(unittest.TestCase):
    def test_fcff_baseline_matches_reported_cents(self) -> None:
        actual = value_per_share()
        difference = actual - REFERENCE_RESULTS["fcff_per_share"]

        self.assertLessEqual(abs(difference), ROUNDING_TOLERANCE_USD)

    def test_fcfe_baseline_matches_reported_cents(self) -> None:
        actual = run_model(base_inputs())["value_per_share"]
        difference = actual - REFERENCE_RESULTS["fcfe_per_share"]

        self.assertLessEqual(abs(difference), ROUNDING_TOLERANCE_USD)

    def test_comparable_baseline_matches_reported_cents(self) -> None:
        actual = comparable_valuation()["value_per_share"]
        difference = actual - REFERENCE_RESULTS["comparable_per_share"]

        self.assertLessEqual(abs(difference), ROUNDING_TOLERANCE_USD)

    def test_candidate_return_volatility_and_reserve_match_reported_rounding(self) -> None:
        weights = PORTFOLIOS["Constrained candidate"]
        metrics = portfolio_metrics(weights)

        self.assertLessEqual(
            abs(metrics["expected_return"] * 100 - 6.58),
            ROUNDING_TOLERANCE_PERCENTAGE_POINTS,
        )
        self.assertLessEqual(
            abs(metrics["volatility"] * 100 - 9.99),
            ROUNDING_TOLERANCE_PERCENTAGE_POINTS,
        )
        self.assertAlmostEqual(metrics["reserve_share"], 0.20, places=12)

    def test_candidate_weights_sum_to_one_and_match_mandate(self) -> None:
        candidate = PORTFOLIOS["Constrained candidate"]

        self.assertAlmostEqual(sum(candidate), 1.0, places=12)
        self.assertEqual(MANDATE["benchmark"], {"BIL": 0.0, "IEF": 0.0, "LQD": 0.40, "VT": 0.60})

    def test_mandate_is_unknown_while_material_requirements_are_missing(self) -> None:
        candidate = PORTFOLIOS["Constrained candidate"]
        metrics = portfolio_metrics(candidate)
        checks = mandate_checks(candidate, expected_return=metrics["expected_return"])

        self.assertEqual(mandate_status(checks), "UNKNOWN")
        gate = committee_decision_gate(mandate_status(checks), "CALCULATED")
        self.assertIn("do not authorize", gate["investment_action"])
        self.assertIn("NOT APPROVED", gate["system_approval_status"])

    def test_benchmark_model_values_are_available_for_comparison(self) -> None:
        benchmark = portfolio_metrics(PORTFOLIOS["Benchmark 40% LQD / 60% VT"])

        self.assertAlmostEqual(benchmark["expected_return"], 0.068, places=12)
        self.assertAlmostEqual(benchmark["volatility"], 0.1046, delta=0.0001)
        self.assertEqual(benchmark["reserve_share"], 0.0)


class HoldingsEvidenceTests(unittest.TestCase):
    def test_valid_dated_holdings_support_valuation_convergence_calculation(self) -> None:
        evidence = load_msft_holding_evidence(EVIDENCE_PATH)
        self.assertEqual(evidence.weight, 0.033)
        self.assertEqual(evidence.observation_date, date(2026, 9, 30))
        self.assertEqual(evidence.publication_date, None)

        exposure = effective_msft_exposure(0.60, evidence, EVIDENCE_CUTOFF)
        self.assertAlmostEqual(exposure, 0.0198, places=12)

        intrinsic = value_per_share()
        scenario = valuation_convergence_scenario(
            vt_weight=0.60,
            evidence=evidence,
            evidence_cutoff=EVIDENCE_CUTOFF,
            calculated_intrinsic_value=intrinsic,
            historical_reference_price=REFERENCE_RESULTS["market_price"],
            reference_price_date=date.fromisoformat(REFERENCE_RESULTS["valuation_date"]),
        )
        expected_return = intrinsic / REFERENCE_RESULTS["market_price"] - 1
        self.assertAlmostEqual(scenario["scenario_return"], expected_return, places=12)
        self.assertAlmostEqual(
            scenario["portfolio_scenario_impact"], 0.0198 * expected_return, places=12
        )
        self.assertEqual(scenario["all_other_portfolio_assets"], "HELD UNCHANGED")
        self.assertIn("LQD bond exposure", scenario["total_msft_issuer_concentration"])
        self.assertEqual(scenario["total_portfolio_risk"], "NOT ESTIMATED")

    def test_missing_holdings_evidence_returns_unknown(self) -> None:
        scenario = valuation_convergence_scenario(
            vt_weight=0.60,
            evidence=MSFTWeightEvidence(),
            evidence_cutoff=EVIDENCE_CUTOFF,
            calculated_intrinsic_value=value_per_share(),
            historical_reference_price=501.02,
            reference_price_date=date(2026, 9, 1),
        )

        self.assertTrue(scenario["status"].startswith("UNKNOWN"))
        self.assertIsNone(scenario["effective_msft_equity_exposure"])
        self.assertIsNone(scenario["portfolio_scenario_impact"])

    def test_future_dated_evidence_returns_unknown(self) -> None:
        evidence = load_msft_holding_evidence(EVIDENCE_PATH)
        future_cutoff = date(2026, 9, 29)

        self.assertIsNone(effective_msft_exposure(0.60, evidence, future_cutoff))

class InvalidInputTests(unittest.TestCase):
    def test_invalid_financial_inputs_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "finite numeric"):
            value_per_share(wacc=float("nan"))

        zero_shares = base_inputs()
        zero_shares["shares"] = 0
        with self.assertRaisesRegex(ValueError, "shares must be positive"):
            run_model(zero_shares)

        nonfinite_growth = base_inputs()
        nonfinite_growth["revenue_growth"][0] = float("inf")
        with self.assertRaisesRegex(ValueError, "finite numeric"):
            run_model(nonfinite_growth)

    def test_invalid_integration_inputs_are_rejected(self) -> None:
        evidence = load_msft_holding_evidence(EVIDENCE_PATH)
        with self.assertRaisesRegex(ValueError, "VT weight"):
            effective_msft_exposure(-0.1, evidence, EVIDENCE_CUTOFF)

        with self.assertRaisesRegex(ValueError, "intrinsic value"):
            valuation_convergence_scenario(
                vt_weight=0.60,
                evidence=MSFTWeightEvidence(),
                evidence_cutoff=EVIDENCE_CUTOFF,
                calculated_intrinsic_value=-1.0,
                historical_reference_price=501.02,
                reference_price_date=date(2026, 9, 1),
            )

        with self.assertRaisesRegex(ValueError, "at least -100%"):
            manual_price_shock_scenario(
                vt_weight=0.60,
                evidence=evidence,
                evidence_cutoff=EVIDENCE_CUTOFF,
                hypothetical_price_return=-1.01,
            )


if __name__ == "__main__":
    unittest.main()
