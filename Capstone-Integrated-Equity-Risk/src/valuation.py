"""Pure valuation building blocks; rates are decimals and money is USD millions.

Adapted conceptually from Project 1 build_dcf.py; no original files are modified.
No market data or recommendation is embedded here.
"""
from math import isfinite


def _finite(*values):
    if not all(isfinite(x) for x in values):
        raise ValueError("inputs must be finite")


def fcff(ebit, tax, depreciation, capex, change_nwc):
    _finite(ebit, tax, depreciation, capex, change_nwc)
    if not 0 <= tax < 1 or depreciation < 0 or capex < 0:
        raise ValueError("invalid tax, depreciation or positive capex")
    return ebit * (1 - tax) + depreciation - capex - change_nwc


def wacc(risk_free, beta, erp, cost_debt, tax, equity_market, debt_book):
    _finite(risk_free, beta, erp, cost_debt, tax, equity_market, debt_book)
    if min(risk_free, beta, erp, cost_debt, debt_book) < 0 or equity_market <= 0 or not 0 <= tax < 1:
        raise ValueError("invalid WACC inputs")
    total = equity_market + debt_book
    return equity_market / total * (risk_free + beta * erp) + debt_book / total * cost_debt * (1 - tax)


def dcf(flows, discount_rate, terminal_growth, financial_assets, operating_reserve, debt, shares):
    flows = tuple(flows)
    _finite(*flows, discount_rate, terminal_growth, financial_assets, operating_reserve, debt, shares)
    if not flows or discount_rate <= terminal_growth or discount_rate <= -1 or terminal_growth <= -1:
        raise ValueError("invalid DCF horizon or terminal rates")
    if min(financial_assets, operating_reserve, debt) < 0 or operating_reserve > financial_assets or shares <= 0:
        raise ValueError("invalid equity bridge or shares")
    pv_flows = sum(flow / (1 + discount_rate) ** (i + 1) for i, flow in enumerate(flows))
    terminal = flows[-1] * (1 + terminal_growth) / (discount_rate - terminal_growth)
    pv_terminal = terminal / (1 + discount_rate) ** len(flows)
    ev = pv_flows + pv_terminal
    equity = ev + financial_assets - operating_reserve - debt
    return {"pv_flows": pv_flows, "pv_terminal": pv_terminal, "enterprise_value": ev,
            "equity_value": equity, "per_share": equity / shares,
            "terminal_share": pv_terminal / ev if ev != 0 else None}


def normalized_dcf(flows, terminal_nopat, discount_rate, terminal_growth, terminal_roic,
                   financial_assets, operating_reserve, debt, shares):
    """FY2031 normalized NOPAT less reinvestment; FY2030 cash flow remains explicit."""
    _finite(terminal_nopat, terminal_growth, terminal_roic)
    if terminal_nopat <= 0 or terminal_growth < 0 or terminal_roic <= 0 or terminal_growth > terminal_roic:
        raise ValueError('invalid terminal NOPAT, growth or incremental ROIC')
    flows = tuple(flows)
    # Reuse bridge and discount validation; replace the perpetuity, not the explicit cash flows.
    result = dcf(flows, discount_rate, terminal_growth, financial_assets, operating_reserve, debt, shares)
    next_nopat = terminal_nopat * (1 + terminal_growth)
    reinvestment = next_nopat * terminal_growth / terminal_roic
    terminal_fcff = next_nopat - reinvestment
    pv_terminal = terminal_fcff / (discount_rate - terminal_growth) / (1 + discount_rate) ** len(flows)
    ev = result['pv_flows'] + pv_terminal
    equity = ev + financial_assets - operating_reserve - debt
    result.update({'pv_terminal': pv_terminal, 'enterprise_value': ev, 'equity_value': equity,
                   'per_share': equity / shares, 'terminal_share': pv_terminal / ev if ev else None,
                   'terminal_roic': terminal_roic, 'next_nopat': next_nopat,
                   'normalized_reinvestment': reinvestment, 'terminal_fcff': terminal_fcff})
    return result
