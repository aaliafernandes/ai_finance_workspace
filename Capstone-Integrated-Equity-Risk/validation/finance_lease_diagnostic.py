"""Partial lease-debt/WACC illustration from saved outputs; does not rerun model.

This is not a complete finance-lease correction: forecast lease reinvestment,
finance lease costs and lease-specific financing rate are not established.
"""
import json
from decimal import Decimal as D, getcontext
from pathlib import Path
getcontext().prec = 35
root = Path(__file__).resolve().parents[1]
saved = json.loads((root / 'outputs/phase-3-results.json').read_text(encoding='utf-8'), parse_float=D)
equity = D('269.05') * D('14773.260')
debt = D('98657')
finance_lease = D('1230')
shares = D('14773.260') * D('1.01')
growth, roic = D('.025'), D('.15')
new_debt = debt + finance_lease
# Assumes the same 4.50% debt-cost proxy applies to incremental finance lease debt.
new_wacc = (equity*(D('.0413')+D('1.2')*D('.0433')) + new_debt*D('.045')*D('.85'))/(equity+new_debt)
print('Illustrative WACC with finance-lease debt, assuming same 4.50% debt-cost proxy:', new_wacc)
for name in ('base', 'downside'):
    item = saved[name]
    explicit_pv = sum(cash / (1+new_wacc)**(i+1) for i, cash in enumerate(item['flows']))
    next_fcff = item['terminal_nopat']*(1+growth)*(1-growth/roic)
    terminal_pv = next_fcff/(new_wacc-growth)/(1+new_wacc)**5
    alternative = (explicit_pv+terminal_pv+D('132420')-D('33292.88')-new_debt)/shares
    print(f'{name}: existing={item["per_share"]:.8f}, partial illustration={alternative:.8f}, difference={alternative-item["per_share"]:+.8f} USD/share')
print('WARNING: partial sensitivity only. FCFF and terminal operating assumptions are held fixed, not a validated correction.')
