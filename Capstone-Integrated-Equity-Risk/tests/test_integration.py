import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from integrated import portfolio, calculate, DOWNSIDE

class IntegrationTests(unittest.TestCase):
    def test_known_portfolio_hand_calculation(self):
        p = portfolio(200, 50, price=100, valuation_price=100, evidence=False)
        self.assertEqual(p['risk_status'], 'FAIL')
        self.assertEqual(p['evidence'], 'UNVERIFIED')
        self.assertAlmostEqual(p['existing_loss_dollars'], 100000)
        self.assertAlmostEqual(p['risk_cap'], .01)
        self.assertAlmostEqual(p['reduction_dollars'], 100000)
        self.assertFalse(p['decision_ready'])

    def test_gate_and_boundaries(self):
        p = portfolio(100 / .85, 75, price=100, valuation_price=100)
        self.assertEqual(p['gate'], 'PASS')
        self.assertEqual(p['risk_status'], 'PASS')
        self.assertAlmostEqual(p['additional_dollars'], 0)
        self.assertEqual(portfolio(100, 100, price=100, valuation_price=100)['gate'], 'FAIL')
        self.assertEqual(portfolio(100, 100, price=100, valuation_price=100)['loss_fraction'], 0)

    def test_missing_and_contradiction(self):
        with self.assertRaises(ValueError): portfolio(100, 50, price=0)
        with self.assertRaises(ValueError): portfolio(100, 50, downside_date='2025-11-04')
        with self.assertRaisesRegex(ValueError, 'reference prices disagree'):
            portfolio(150, 90, price=268, valuation_price=269.05)
        with self.assertRaises((TypeError, ValueError)): portfolio(None, 50)

    def test_forecast_direction(self):
        self.assertLess(calculate(DOWNSIDE)['per_share'], calculate()['per_share'])

if __name__ == '__main__': unittest.main()
