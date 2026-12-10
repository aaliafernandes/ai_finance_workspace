"""Generate reproducible analytical outputs, not a locked experiment."""
import csv
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from integrated import BASE, DOWNSIDE, PRICE, calculate, portfolio, RESERVE, ASSETS, DEBT, SHARES
from valuation import dcf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'outputs'
OUT.mkdir(exist_ok=True)
base = calculate()
down = calculate(DOWNSIDE)
result = {'cutoff': '2025-11-03 23:59 America/New_York (proposed; source availability unverified)', 'price': PRICE, 'base': base, 'downside': down,
          'portfolio': portfolio(base['per_share'], down['per_share'], evidence=False),
          'warning': 'SUPERSEDES prior diagnostic DCF. UNVERIFIED source timing, evidence and transition; scenario is not a recommendation.'}
(OUT / 'phase-3-results.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')

cases = [('base', {}, {}), ('wacc_8pct', {}, {'rate': .08}), ('wacc_10pct', {}, {'rate': .10}),
         ('terminal_1_5pct', {}, {'growth': .015}), ('terminal_3pct', {}, {'growth': .03}),
         ('terminal_roic_10pct', {}, {'terminal_roic': .10}), ('terminal_roic_20pct', {}, {'terminal_roic': .20}),
         ('reserve_zero', {}, {'reserve': 0}), ('reserve_all_cash', {}, {'reserve': 35934}),
         ('dilution_zero', {}, {'dilution': 0}), ('dilution_2pct', {}, {'dilution': .02})]
cases.extend(('downside_' + k, {k: v}, {}) for k, v in DOWNSIDE.items())
cases.append(('downside_joint', DOWNSIDE, {}))
with (OUT / 'phase-3-sensitivities.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['case', 'value_usd_per_share', 'enterprise_usd_m', 'wacc', 'terminal_growth', 'terminal_roic', 'operating_reserve_usd_m'])
    for name, overrides, params in cases:
        v = calculate(overrides, **params)
        writer.writerow([name, f"{v['per_share']:.8f}", f"{v['enterprise_value']:.8f}", f"{v['wacc']:.8f}", params.get('growth', .025), params.get('terminal_roic', .15), params.get('reserve', RESERVE)])
legacy = dcf(base['flows'], base['wacc'], .025, ASSETS, RESERVE, DEBT, SHARES * 1.01)
(OUT / 'terminal-transition-diagnostic.json').write_text(json.dumps({
    'old_method_superseded_not_valid': legacy['per_share'],
    'approved_immediate_normalization': base['per_share'],
    'difference_per_share': base['per_share'] - legacy['per_share'],
    'limitation': 'Old perpetuity grows FCFF without justified reinvestment; this is a diagnostic comparison, not an approved alternative or a gradual transition.'
}, indent=2) + '\n', encoding='utf-8')
print('Phase 3 outputs generated; decision-ready status UNVERIFIED.')
