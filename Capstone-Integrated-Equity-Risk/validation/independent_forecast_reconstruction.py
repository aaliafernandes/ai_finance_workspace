"""Independent Decimal forecast rebuild from historical CSV and documented assumptions.

Does not import the production forecast, valuation, or risk modules. Compares
approved base and downside FCFF against saved outputs; does not run the locked case.
"""
import csv
import json
from decimal import Decimal as D, getcontext
from pathlib import Path

getcontext().prec = 35
ROOT = Path(__file__).resolve().parents[1]
with (ROOT / 'data/processed/aapl_fy2025_historical.csv').open(encoding='utf-8', newline='') as f:
    hist = {(r['statement'], r['line_item']): D(r['value_usd_millions']) for r in csv.DictReader(f)}
saved = json.loads((ROOT / 'outputs/phase-3-results.json').read_text(encoding='utf-8'), parse_float=D)
I, B = 'income_statement', 'balance_sheet'
sales, costs = hist[I, 'total_net_sales'], hist[I, 'total_cost_of_sales']
base = {
    'pg': ['.035','.035','.03','.03','.025'], 'sg':['.10','.09','.08','.07','.06'],
    'pm':['.37','.37','.368','.368','.365'], 'sm':['.755','.755','.75','.75','.745'],
    'rd':['.083','.083','.082','.082','.081'], 'sa':['.066']*5,
    'da':['.028']*5, 'capex':['.031']*5,
}
down = {
    'pg':['-.02','.01','.015','.02','.02'], 'sg':['.05','.05','.05','.04','.04'],
    'pm':['.35','.348','.345','.345','.34'], 'sm':['.72','.715','.71','.705','.70'],
    'rd':['.086']*5, 'sa':['.07']*5, 'da':['.029']*5, 'capex':['.036']*5,
}

def reconstruct(params):
    products = hist[I, 'products_net_sales']
    services = hist[I, 'services_net_sales']
    prior_nwc = (hist[B, 'accounts_receivable_net'] + hist[B, 'vendor_non_trade_receivables']
                 + hist[B, 'inventories'] + hist[B, 'other_current_assets'] - hist[B, 'accounts_payable']
                 - hist[B, 'other_current_liabilities'] + D('2117') - hist[B, 'deferred_revenue'])
    flows, rows = [], []
    for i in range(5):
        products *= 1 + D(params['pg'][i])
        services *= 1 + D(params['sg'][i])
        total = products + services
        cogs = products * (1 - D(params['pm'][i])) + services * (1 - D(params['sm'][i]))
        ebit = total - cogs - total * D(params['rd'][i]) - total * D(params['sa'][i])
        da, capex = total * D(params['da'][i]), total * D(params['capex'][i])
        nwc = (total * (hist[B, 'accounts_receivable_net'] + hist[B, 'vendor_non_trade_receivables']
                        + hist[B, 'other_current_assets'] - hist[B, 'other_current_liabilities']
                        + D('2117') - hist[B, 'deferred_revenue']) / sales
               + cogs * (hist[B, 'inventories'] - hist[B, 'accounts_payable']) / costs)
        cash = ebit * D('.85') + da - capex - (nwc - prior_nwc)
        rows.append((products, services, ebit, da, capex, nwc, cash))
        flows.append(cash)
        prior_nwc = nwc
    return rows, flows

for name, assumptions in [('base', base), ('downside', down)]:
    rows, flows = reconstruct(assumptions)
    def load_reference(kind):
        path = ROOT / f'validation/reference-forecast/scenario_{name}_{kind}.csv'
        with path.open(encoding='utf-8', newline='') as f:
            reader = csv.reader(f)
            next(reader)
            return {line[0]: [D(v) for v in line[1:]] for line in reader}
    income = load_reference('income_statement')
    fcff_ref = load_reference('fcff')
    for i, (actual, target) in enumerate(zip(flows, saved[name]['flows'])):
        assert abs(actual - target) < D('.00001'), f'{name} FY{2026+i} FCFF mismatch'
        for idx, ref in ((0, income['Products revenue']), (1, income['Services revenue']),
                         (2, income['Operating income']), (3, fcff_ref['D&A']),
                         (4, fcff_ref['Capital expenditures']), (5, fcff_ref['Operating NWC']),
                         (6, fcff_ref['FCFF'])):
            assert abs(rows[i][idx] - ref[i]) < D('.002'), f'{name} FY{2026+i} component {idx} mismatch'
    assert abs(rows[-1][2] * D('.85') - saved[name]['terminal_nopat']) < D('.00001')
    print(f'PASS: {name}, 35 independently reconstructed annual components match saved rounded Project 1 references; FCFF and terminal NOPAT match capstone outputs.')

print('Scope: independent formulas conditional on the same historical CSV and assumptions; no independent source or human review; no locked changed-input case run.')
