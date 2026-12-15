import unittest
from pathlib import Path

from hallucination_engine.cli import main
from hallucination_engine.detector import verify_groundedness


class TestHallucinationDetector(unittest.TestCase):
    def test_detects_numeric_mismatch_and_unsupported_claim(self):
        sources = ["Worker leases expire after 30 seconds."]
        response = "Worker leases expire after 90 seconds. The system also mines cryptocurrency."
        report = verify_groundedness(response, sources)
        self.assertEqual(report.total_claims, 2)
        self.assertEqual(report.supported_claims, 0)
        self.assertEqual(report.audits[0].status, "NUMERIC_MISMATCH")
        self.assertEqual(report.audits[1].status, "UNSUPPORTED")

    def test_supported_claim_and_empty_sources_guard(self):
        report = verify_groundedness("HTTP 429 indicates Too Many Requests.", ["HTTP 429 indicates Too Many Requests."])
        self.assertEqual(report.groundedness_rate, 1.0)
        with self.assertRaises(ValueError):
            verify_groundedness("Hello world test.", [])

    def test_cli_runs(self):
        sample = Path(__file__).resolve().parent.parent / "data" / "sample_cases.json"
        self.assertEqual(main(["--input", str(sample)]), 0)


if __name__ == "__main__":
    unittest.main()
