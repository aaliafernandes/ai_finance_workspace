"""Historical scenario calculations. Educational only; no trade recommendation."""
from __future__ import annotations
import copy
import math
import build_proforma as forecast
from valuation import normalized_dcf, fcff, wacc

PRICE = 269.05
DATE = "2025-11-03"
ASSETS = 132420.0
DEBT = 98657.0
SHARES = 14773.260
RESERVE = 416161.0 * .08
TAX = .15
GROWTH = .025

DOWNSIDE = {
    "products_growth": [-.02, .01, .015, .02, .02],
    "services_growth": [.05, .05, .05, .04, .04],
    "products_gross_margin": [.35, .348, .345, .345, .34],
    "services_gross_margin": [.72, .715, .71, .705, .70],
    "rnd_percent_revenue": [.086] * 5,
    "sga_percent_revenue": [.07] * 5,
    "da_percent_revenue": [.029] * 5,
    "capex_percent_revenue": [.036] * 5,
}
BASE = copy.deepcopy(forecast.ASSUMPTIONS)


def generate_forecast(overrides=None):
    old = forecast.ASSUMPTIONS
    try:
        forecast.ASSUMPTIONS = copy.deepcopy(BASE)
        forecast.ASSUMPTIONS.update(copy.deepcopy(overrides or {}))
        rows, checks = forecast.build_model()
    finally:
        forecast.ASSUMPTIONS = old
    prior = 39777 + 33180 + 5718 + 14585 - 69860 - (66387 - 2117) - 9055
    flows = []
    for row in rows:
        nwc = (row['accounts_receivable_net'] + row['vendor_non_trade_receivables'] + row['inventory']
               + row['other_current_assets'] - row['accounts_payable']
               - (row['other_current_liabilities'] - row['current_lease_liabilities_memo']) - row['deferred_revenue'])
        flows.append(fcff(row['operating_income'], TAX, row['depreciation_and_amortization'],
                          -row['capital_expenditures'], nwc - prior))
        prior = nwc
    return rows, flows, checks


def calculate(overrides=None, rate=None, growth=GROWTH, reserve=RESERVE, dilution=.01, terminal_roic=.15):
    if not math.isfinite(dilution) or dilution < 0:
        raise ValueError('invalid dilution')
    rows, flows, checks = generate_forecast(overrides)
    cost = wacc(.0413, 1.2, .0433, .045, TAX, PRICE * SHARES, DEBT) if rate is None else rate
    last = rows[-1]
    terminal_reinvestment = (-last['capital_expenditures'] - last['depreciation_and_amortization'])
    # The NWC change is recovered from FCFF identity; a negative rate cannot support positive growth with positive ROIC.
    nopat = last['operating_income'] * (1 - TAX)
    result = normalized_dcf(flows, nopat, cost, growth, terminal_roic, ASSETS, reserve, DEBT, SHARES * (1 + dilution))
    terminal_reinvestment += nopat + last['depreciation_and_amortization'] + last['capital_expenditures'] - flows[-1]
    result.update({'wacc': cost, 'flows': flows, 'terminal_nopat': nopat,
                   'explicit_final_year_reinvestment': terminal_reinvestment, 'forecast_checks': len(checks)})
    return result


def portfolio(base, downside, price=PRICE, base_date=DATE, downside_date=DATE, evidence=False, valuation_price=PRICE):
    """Evaluate each mandate rule; conditional decisions remain possible with caveats.

    `decision_ready` reflects the caller's evidence attestation for a committee
    decision; it does not independently verify evidence or approve a trade.
    `purchase_eligibility` separately requires valuation, risk and evidence to pass,
    as well as available capacity. Unverified evidence defaults to fail closed.
    """
    if not isinstance(evidence, bool):
        raise ValueError('evidence must be explicitly verified or unverified')
    vals = (base, downside, price, valuation_price)
    if not all(math.isfinite(x) for x in vals) or base <= 0 or downside < 0 or price <= 0:
        raise ValueError('invalid values')
    if base_date != downside_date or base_date != DATE:
        raise ValueError('STOP: inconsistent shared information cutoff')
    if not math.isclose(price, valuation_price, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError('STOP: valuation and portfolio reference prices disagree')
    margin = (base - price) / base
    loss = max(0.0, (price - downside) / price)
    risk_cap = min(1.0, .005 / loss) if loss > 0 else 1.0
    max_weight = min(.05, risk_cap)
    current = .02
    breach = current * loss > .005 + 1e-12
    reduction = max(0.0, current - max_weight)
    eligible = margin >= .15 - 1e-12
    capacity = max(0.0, max_weight - current)
    if not eligible or breach:
        purchase = 'BLOCKED'
    elif not evidence:
        purchase = 'UNVERIFIED'
    elif capacity <= 1e-12:
        purchase = 'NO_CAPACITY'
    else:
        purchase = 'ELIGIBLE'
    extra = capacity if purchase == 'ELIGIBLE' else 0.0
    return {'margin_of_safety': margin, 'gate': 'PASS' if eligible else 'FAIL',
            'risk_status': 'FAIL' if breach else 'PASS', 'evidence': 'PASS' if evidence else 'UNVERIFIED',
            'purchase_eligibility': purchase,
            'committee_decision_readiness': 'EVIDENCE_DECLARED' if evidence else 'CONDITIONAL',
            'decision_ready': evidence, 'loss_fraction': loss,
            'existing_loss_dollars': 10_000_000 * current * loss, 'risk_cap': risk_cap,
            'max_weight': max_weight, 'additional_weight': extra, 'reduction_weight': reduction,
            'additional_dollars': extra * 10_000_000, 'reduction_dollars': reduction * 10_000_000}
