"""Recompute approved stress independently from forecast rows and Decimal formulas."""
import copy
import json
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'src'))
import build_proforma as model
from integrated import DOWNSIDE

getcontext().prec = 35
out = json.loads((root / 'outputs/ai-reviewed-comparison.json').read_text(encoding='utf-8'), parse_float=D)
orig = copy.deepcopy(model.ASSUMPTIONS)
equity = D('269.05') * D('14773.260')
debt = D('98657')
rate = (equity * (D('.0413') + D('1.2') * D('.0433')) + debt * D('.045') * D('.85')) / (equity + debt)

def recalculate(margins):
    model.ASSUMPTIONS = copy.deepcopy(orig)
    model.ASSUMPTIONS.update(copy.deepcopy(DOWNSIDE))
    model.ASSUMPTIONS['products_gross_margin'] = margins
    rows, _ = model.build_model()
    prior = D('39777') + D('33180') + D('5718') + D('14585') - D('69860') - (D('66387') - D('2117')) - D('9055')
    flows = []
    for row in rows:
        x = {k: D(str(v)) for k, v in row.items()}
        nwc = x['accounts_receivable_net'] + x['vendor_non_trade_receivables'] + x['inventory'] + x['other_current_assets'] - x['accounts_payable'] - x['other_current_liabilities'] + x['current_lease_liabilities_memo'] - x['deferred_revenue']
        flows.append(x['operating_income'] * D('.85') + x['depreciation_and_amortization'] + x['capital_expenditures'] - (nwc - prior))
        prior = nwc
    next_nopat = D(str(rows[-1]['operating_income'])) * D('.85') * D('1.025')
    terminal = next_nopat * (1 - D('.025') / D('.15')) / (rate - D('.025'))
    ev = sum(v / (1 + rate) ** (i + 1) for i, v in enumerate(flows)) + terminal / (1 + rate) ** 5
    return (ev + D('132420') - D('33292.88') - debt) / (D('14773.260') * D('1.01'))

try:
    for label, margins in [('before', [.35, .348, .345, .345, .34]), ('after', [.345, .343, .34, .34, .335])]:
        price = recalculate(margins)
        assert abs(price - out[label + '_downside']) < D('.000001')
        loss = (D('269.05') - price) / D('269.05')
        risk = out[label + '_risk']
        assert abs(loss * D('200000') - risk['existing_loss_dollars']) < D('.00001')
        assert abs((D('.02') - D('.005') / loss) * D('10000000') - risk['reduction_dollars']) < D('.00001')
    print('PASS: independently recomputed both reviewed DCFs and portfolio losses/reductions from shared forecast rows.')
    print('Scope: independent formulas, not an independent forecast implementation or source audit.')
finally:
    model.ASSUMPTIONS = orig
