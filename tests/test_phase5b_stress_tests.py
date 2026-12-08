"""Verify Phase 5B financial stress-test outputs and integration boundaries."""
from pathlib import Path
import unittest

from corporate import CAPEX, OPERATING_EXPENSE_RATIO, value_per_share
from integration import load_msft_holding_evidence
from scenarios import (
    capex_stress_test,
    fcff_growth_stress_test,
    operating_margin_stress_test,
)


ROOT = Path(__file__).resolve().parents[1]


class Phase5BStressTests(unittest.TestCase):
    def test_fcff_growth_change_flows_through_existing_integration(self) -> None:
        evidence = load_msft_holding_evidence(ROOT / "data" / "vt_holdings.json")
        result = fcff_growth_stress_test(-0.02, msft_holding_evidence=evidence)

        self.assertAlmostEqual(result["baseline_output_usd_per_share"], value_per_share())
        self.assertLess(
            result["changed_output_usd_per_share"],
            result["baseline_output_usd_per_share"],
        )
        self.assertLess(
            result["changed_portfolio_scenario_impact"],
            result["baseline_portfolio_scenario_impact"],
        )
        self.assertEqual(result["portfolio_scenario_status"].split(" — ")[0], "CALCULATED")

    def test_capex_stress_remains_fcfe_only(self) -> None:
        changed_capex = [value * 1.10 for value in CAPEX]
        result = capex_stress_test(changed_capex)

        self.assertEqual(result["changed_input"], changed_capex)
        self.assertLess(
            result["changed_output_usd_per_share"],
            result["baseline_output_usd_per_share"],
        )
        self.assertIsNone(result["portfolio_scenario_impact"])
        self.assertIn("no validated FCFE-to-FCFF bridge", result["portfolio_impact_status"])

    def test_operating_margin_stress_remains_fcfe_only(self) -> None:
        changed_ratio = OPERATING_EXPENSE_RATIO + 0.02
        result = operating_margin_stress_test(changed_ratio)

        self.assertAlmostEqual(result["changed_input"], 0.232)
        self.assertLess(
            result["changed_output_usd_per_share"],
            result["baseline_output_usd_per_share"],
        )
        self.assertIsNone(result["portfolio_scenario_impact"])
        self.assertIn("no validated FCFE-to-FCFF bridge", result["portfolio_impact_status"])


if __name__ == "__main__":
    unittest.main()
