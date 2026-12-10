"""Independently recompute DCF, bridge and risk from preserved output inputs.

This does not import the production finance code. It verifies arithmetic conditional
on forecast cash flows, not the financial validity of those flows or assumptions.
"""
import json
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 40
root = Path(__file__).resolve().parents[1]
data = json.loads((root / 'outputs' / 'phase-3-results.json').read_text(encoding='utf-8'), parse_float=Decimal)
D = Decimal
equity = D('269.05') * D('14773.260')
debt = D('98657')
wacc = (equity * (D('.0413') + D('1.2') * D('.0433')) + debt * D('.045') * D('.85')) / (equity + debt)
shares = D('14773.260') * D('1.01')
for name in ('base', 'downside'):
    case = data[name]
    flows = case['flows']
    pv = sum(x / (1 + wacc) ** (i + 1) for i, x in enumerate(flows))
    next_nopat = case['terminal_nopat'] * D('1.025')
    reinvestment = next_nopat * D('.025') / D('.15')
    terminal = (next_nopat - reinvestment) / (wacc - D('.025')) / (1 + wacc) ** len(flows)
    assert abs(reinvestment - case['normalized_reinvestment']) < D('.000001')
    ev = pv + terminal
    bridge = ev + D('132420') - D('33292.88') - debt
    assert abs(wacc - case['wacc']) < D('1e-14')
    assert abs(ev - case['enterprise_value']) < D('.00001')
    assert abs(bridge - case['equity_value']) < D('.00001')
    assert abs(bridge / shares - case['per_share']) < D('.00000001')
loss = (D('269.05') - data['downside']['per_share']) / D('269.05')
cap = D('.005') / loss
assert abs(loss * D('200000') - data['portfolio']['existing_loss_dollars']) < D('.000001')
assert abs((D('.02') - cap) * D('10000000') - data['portfolio']['reduction_dollars']) < D('.000001')
print('PASS: independent Decimal WACC, both DCFs, bridges, per-share values, scenario loss and reduction.')
print('Scope: conditional arithmetic only; forecast assumptions and terminal economics remain unverified.')
