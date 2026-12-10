import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from valuation import dcf, fcff, wacc, normalized_dcf


class ValuationChecks(unittest.TestCase):
    def test_hand_calculated_fcff_and_wacc(self):
        self.assertAlmostEqual(fcff(100, .2, 10, 15, 5), 70)
        self.assertAlmostEqual(wacc(.04, 1, .05, .05, .2, 80, 20), .08)

    def test_one_year_dcf_and_bridge(self):
        # 110/1.1 + (110*1.02/(.10-.02))/1.1 = 1375.
        result = dcf([110], .10, .02, 50, 10, 20, 10)
        self.assertAlmostEqual(result["enterprise_value"], 1375)
        self.assertAlmostEqual(result["equity_value"], 1395)
        self.assertAlmostEqual(result["per_share"], 139.5)

    def test_reject_invalid_assumptions(self):
        for args in [([100], .02, .02, 10, 0, 0, 1), ([100], .1, .02, 10, 11, 0, 1), ([100], .1, .02, 10, 0, 0, 0)]:
            with self.assertRaises(ValueError):
                dcf(*args)
        with self.assertRaises(ValueError):
            fcff(100, .2, 10, -15, 5)
        with self.assertRaises(ValueError):
            wacc(.04, 1, .05, .05, .2, 0, 20)

    def test_normalized_terminal_reinvestment(self):
        result = normalized_dcf([100], 120, .10, .02, .10, 0, 0, 0, 1)
        self.assertAlmostEqual(result['next_nopat'], 122.4)
        self.assertAlmostEqual(result['normalized_reinvestment'], 24.48)
        self.assertAlmostEqual(result['terminal_fcff'], 97.92)
        self.assertAlmostEqual(result['enterprise_value'], 100/1.1 + (97.92/.08)/1.1)
        with self.assertRaises(ValueError):
            normalized_dcf([100], 120, .10, .02, 0, 0, 0, 0, 1)


if __name__ == "__main__":
    unittest.main()
