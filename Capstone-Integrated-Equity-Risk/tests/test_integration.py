import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from integrated import portfolio, calculate, DOWNSIDE

class IntegrationTests(unittest.TestCase):
    def test_separate_purchase_and_committee_statuses(self):
        # Independent gates: decision readiness is about evidence, not permission to buy.
        cases = [
            (100, 100, True, 'FAIL', 'PASS', 'PASS', 'BLOCKED', True),
            (200, 10, True, 'PASS', 'FAIL', 'PASS', 'BLOCKED', True),
            (200, 100, False, 'PASS', 'PASS', 'UNVERIFIED', 'UNVERIFIED', False),
            (200, 100, True, 'PASS', 'PASS', 'PASS', 'ELIGIBLE', True),
            (200, 10, False, 'PASS', 'FAIL', 'UNVERIFIED', 'BLOCKED', False),
        ]
        for base, downside, evidence, gate, risk, ev, purchase, ready in cases:
            with self.subTest(gate=gate, risk=risk, evidence=ev):
                p = portfolio(base, downside, price=100, valuation_price=100, evidence=evidence)
                self.assertEqual((p['gate'], p['risk_status'], p['evidence']), (gate, risk, ev))
                self.assertEqual(p['purchase_eligibility'], purchase)
                self.assertEqual(p['decision_ready'], ready)
                self.assertEqual(p['committee_decision_readiness'], 'EVIDENCE_DECLARED' if evidence else 'CONDITIONAL')
                self.assertEqual(p['additional_dollars'] > 0, purchase == 'ELIGIBLE')
        self.assertEqual(portfolio(200, 100, price=100, valuation_price=100)['purchase_eligibility'], 'UNVERIFIED')
        at_limit = portfolio(200, 75, price=100, valuation_price=100, evidence=True)
        self.assertEqual(at_limit['purchase_eligibility'], 'NO_CAPACITY')
        self.assertEqual(at_limit['additional_dollars'], 0)
        with self.assertRaises(ValueError):
            portfolio(200, 100, price=100, valuation_price=100, evidence='verified')

    def test_approved_reviewed_baseline(self):
        from integrated import PRICE
        reviewed = dict(DOWNSIDE, products_gross_margin=[.345, .343, .34, .34, .335])
        base = calculate()['per_share']
        original = calculate(DOWNSIDE)['per_share']
        downside = calculate(reviewed)['per_share']
        p = portfolio(base, downside, evidence=False)
        self.assertEqual(PRICE, 269.05)
        self.assertAlmostEqual(base, 116.41341732552532)
        self.assertAlmostEqual(original, 90.33016995644157)
        self.assertAlmostEqual(downside, 89.26643107129085)
        self.assertAlmostEqual(p['margin_of_safety'], -1.3111597114932125)
        self.assertAlmostEqual(p['existing_loss_dollars'], 133643.24023691443)
        self.assertAlmostEqual(p['max_weight'], .007482608160556884)
        self.assertAlmostEqual(p['reduction_dollars'], 125173.91839443117)
        self.assertEqual((p['gate'], p['risk_status'], p['evidence'], p['purchase_eligibility']),
                         ('FAIL', 'FAIL', 'UNVERIFIED', 'BLOCKED'))
        self.assertEqual(p['committee_decision_readiness'], 'CONDITIONAL')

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
