"""Prepared fail-closed cross-component tests; not run during Phase 5A."""
from datetime import date
import unittest

from corporate import REFERENCE_RESULTS, value_per_share
from integration import (
    MSFTWeightEvidence,
    committee_decision_gate,
    valuation_convergence_scenario,
)


EVIDENCE_CUTOFF = date(2026, 12, 7)
VT_WEIGHT = 0.60


class CorporatePortfolioEvidenceFailureTests(unittest.TestCase):
    def assert_corporate_value_survives_but_integration_blocks(
        self, evidence: MSFTWeightEvidence
    ) -> None:
        corporate_value = value_per_share()
        self.assertGreater(corporate_value, 0)

        scenario = valuation_convergence_scenario(
            vt_weight=VT_WEIGHT,
            evidence=evidence,
            evidence_cutoff=EVIDENCE_CUTOFF,
            calculated_intrinsic_value=corporate_value,
            historical_reference_price=REFERENCE_RESULTS["market_price"],
            reference_price_date=date.fromisoformat(
                REFERENCE_RESULTS["valuation_date"]
            ),
        )
        self.assertTrue(scenario["status"].startswith("UNKNOWN"))
        self.assertIsNone(scenario["portfolio_scenario_impact"])

        gate = committee_decision_gate(
            mandate_status="UNKNOWN",
            scenario_status=scenario["status"],
            ai_decision_use_status="BLOCKED",
        )
        self.assertEqual(gate["system_verdict"], "DEFER")
        self.assertIn("NOT APPROVED", gate["system_approval_status"])
        self.assertIn("do not authorize", gate["investment_action"].lower())

    def test_missing_msft_holdings_preserves_valuation_but_blocks_integration(self) -> None:
        self.assert_corporate_value_survives_but_integration_blocks(
            MSFTWeightEvidence()
        )

    def test_invalid_source_msft_holdings_preserves_valuation_but_blocks_integration(self) -> None:
        invalid_evidence = MSFTWeightEvidence(
            weight=0.033,
            observation_date=date(2026, 9, 30),
            source_available_date=date(2026, 12, 7),
            retrieval_date=date(2026, 12, 7),
            source_url="https://invalid.example/holdings.pdf",
            document_code="NOT_THE_VERIFIED_DOCUMENT",
            page=2,
            verified=True,
        )
        self.assert_corporate_value_survives_but_integration_blocks(
            invalid_evidence
        )


if __name__ == "__main__":
    unittest.main()
