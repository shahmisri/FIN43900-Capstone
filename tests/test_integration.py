from datetime import date
import unittest

from integration import MSFTWeightEvidence, effective_msft_exposure


class IntegrationEvidenceTests(unittest.TestCase):
    def test_missing_weight_keeps_exposure_unknown(self) -> None:
        evidence = MSFTWeightEvidence()

        self.assertIsNone(effective_msft_exposure(0.60, evidence, date(2026, 12, 7)))


if __name__ == "__main__":
    unittest.main()
