"""Approved downside-path stress; distinct from baseline and locked experiment."""
import json
from decimal import Decimal, getcontext
from pathlib import Path

from integrated import ASSETS, DEBT, DOWNSIDE, GROWTH, PRICE, RESERVE, SHARES, calculate, portfolio

getcontext().prec = 40
root = Path(__file__).resolve().parents[1]
saved = json.loads((root / 'outputs/ai-reviewed-comparison.json').read_text(encoding='utf-8'))
review_path = [.345, .343, .34, .34, .335]
if saved['reviewed_margin'] != review_path:
    raise ValueError('Approved baseline path does not match saved artifact')
assumptions = dict(DOWNSIDE, products_gross_margin=review_path)
base = calculate()
baseline = calculate(assumptions)
stress = calculate(assumptions, rate=.10, terminal_roic=.10, growth=.025)
if abs(baseline['per_share'] - saved['after_downside']) > 1e-8:
    raise ValueError('Recalculated baseline does not match preserved reviewed value')
baseline_risk = portfolio(base['per_share'], baseline['per_share'], evidence=False)
stress_risk = portfolio(base['per_share'], stress['per_share'], evidence=False)

# Independently recompute DCF and risk using Decimal, conditional on engine forecast rows.
d = lambda x: Decimal(str(x))
one, rate, growth, roic = d(1), d(.10), d(.025), d(.10)
fcffs = [d(x) for x in stress['flows']]
next_nopat = d(stress['terminal_nopat']) * (one + growth)
terminal_fcff = next_nopat * (one - growth / roic)
pv = sum((flow / (one + rate) ** i for i, flow in enumerate(fcffs, 1)), d(0))
pv += terminal_fcff / (rate - growth) / (one + rate) ** len(fcffs)
value = (pv + d(ASSETS) - d(RESERVE) - d(DEBT)) / (d(SHARES) * d(1.01))
loss_fraction = max(d(0), (d(PRICE) - value) / d(PRICE))
loss = d(200000) * loss_fraction
weight = min(d(.05), d(.005) / loss_fraction) if loss_fraction else d(.05)
reduction = max(d(0), d(.02) - weight) * d(10000000)
for actual, expected in ((value, stress['per_share']), (loss, stress_risk['existing_loss_dollars']),
                         (weight, stress_risk['max_weight']), (reduction, stress_risk['reduction_dollars'])):
    if abs(actual - d(expected)) > d('0.0000001'):
        raise ValueError('Independent conditional calculation does not reconcile')

out = {'scope': 'Approved reviewed downside path with simultaneous WACC and terminal ROIC stress; not the locked experiment',
       'reference_price': PRICE, 'base_gate_value_held_fixed': base['per_share'],
       'baseline': {'wacc': baseline['wacc'], 'terminal_roic': .15, 'terminal_growth': GROWTH,
                    'value_per_share': baseline['per_share'], 'risk': baseline_risk},
       'combined_stress': {'wacc': .10, 'terminal_roic': .10, 'terminal_growth': .025,
                           'reviewed_margin_path': review_path, 'value_per_share': stress['per_share'],
                           'risk': stress_risk},
       'independent_decimal': {'value_per_share': str(value), 'scenario_loss_usd': str(loss),
                               'max_weight_fraction': str(weight), 'reduction_usd': str(reduction)},
       'validation_scope': 'Separate Decimal formulas use engine-generated forecast rows; not independent forecast or source validation.'}
target = root / 'outputs/combined-downside-sensitivity.json'
target.write_text(json.dumps(out, indent=2) + '\n', encoding='utf-8')
print(json.dumps(out, indent=2))
