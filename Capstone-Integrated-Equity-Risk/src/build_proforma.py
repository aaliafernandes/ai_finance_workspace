"""Build a linked FY2026–FY2030 Apple three-statement pro-forma.

Educational coursework only; not investment advice. All monetary values are
USD millions except EPS and share counts. The model uses the FY2025 historical
dataset and clearly labeled forward assumptions; it does not perform a DCF.
"""

from __future__ import annotations

import csv
import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HISTORICAL_FILE = ROOT / "data" / "processed" / "aapl_fy2025_historical.csv"
OUTPUT_DIR = ROOT / "outputs"
TOLERANCE = 0.5
YEARS = [2026, 2027, 2028, 2029, 2030]


def reconcile_base_year() -> None:
    """Load and run the adjacent base-year validator without PATH assumptions."""
    validator_path = Path(__file__).with_name("validate_base_year.py")
    spec = importlib.util.spec_from_file_location("validate_base_year", validator_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load base-year validator: {validator_path}")
    validator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)
    validator.reconcile()

# Forward assumptions are student assumptions documented in docs/forecast_drivers.md.
ASSUMPTIONS = {
    "products_growth": [0.035, 0.035, 0.030, 0.030, 0.025],
    "services_growth": [0.100, 0.090, 0.080, 0.070, 0.060],
    "products_gross_margin": [0.370, 0.370, 0.368, 0.368, 0.365],
    "services_gross_margin": [0.755, 0.755, 0.750, 0.750, 0.745],
    "rnd_percent_revenue": [0.083, 0.083, 0.082, 0.082, 0.081],
    "sga_percent_revenue": [0.066, 0.066, 0.066, 0.066, 0.066],
    "tax_rate": [0.150] * 5,
    "da_percent_revenue": [0.028] * 5,
    "capex_percent_revenue": [0.031] * 5,
    "sbc_percent_revenue": [0.031] * 5,
    "cash_percent_revenue": [0.080] * 5,
    "minimum_cash": 35934.0,
    "dividend_payout": [0.140] * 5,
    "buyback_payout": [0.750] * 5,
    "diluted_share_decline": [0.015, 0.014, 0.013, 0.012, 0.010],
}


def load_historical() -> dict[tuple[str, str], float]:
    values: dict[tuple[str, str], float] = {}
    with HISTORICAL_FILE.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            values[(row["statement"], row["line_item"])] = float(row["value_usd_millions"])
    return values


def h(data: dict[tuple[str, str], float], statement: str, item: str) -> float:
    return data[(statement, item)]


def ratio(value: float, denominator: float) -> float:
    return value / denominator


def fail_if_not_close(name: str, calculated: float, expected: float) -> None:
    difference = calculated - expected
    if abs(difference) > TOLERANCE:
        raise AssertionError(
            f"FAIL — {name}: calculated {calculated:,.1f}, expected {expected:,.1f}, "
            f"difference {difference:,.1f} USD millions"
        )


def build_model() -> tuple[list[dict[str, float]], list[str]]:
    """Return forecast rows and year-by-year validation messages."""
    historical = load_historical()
    inc, bal, cfs = "income_statement", "balance_sheet", "cash_flow"
    revenue_2025 = h(historical, inc, "total_net_sales")
    cost_2025 = h(historical, inc, "total_cost_of_sales")

    drivers = {
        "ar_days": h(historical, bal, "accounts_receivable_net") / revenue_2025 * 365,
        "vendor_ar_days": h(historical, bal, "vendor_non_trade_receivables") / revenue_2025 * 365,
        "inventory_days": h(historical, bal, "inventories") / cost_2025 * 365,
        "ap_days": h(historical, bal, "accounts_payable") / cost_2025 * 365,
        "other_current_assets_pct": ratio(h(historical, bal, "other_current_assets"), revenue_2025),
        "other_current_liabilities_pct": ratio(h(historical, bal, "other_current_liabilities"), revenue_2025),
        "deferred_revenue_pct": ratio(h(historical, bal, "deferred_revenue"), revenue_2025),
        "other_noncurrent_assets_pct": ratio(h(historical, bal, "other_noncurrent_assets"), revenue_2025),
        "other_noncurrent_liabilities_pct": ratio(h(historical, bal, "other_noncurrent_liabilities"), revenue_2025),
        "current_lease_liabilities_pct": (1579.0 + 538.0) / revenue_2025,
        "noncurrent_lease_liabilities_pct": (10911.0 + 692.0) / revenue_2025,
        "net_other_pct": ratio(h(historical, inc, "other_income_expense_net"), revenue_2025),
    }

    prior = {
        "products_revenue": h(historical, inc, "products_net_sales"),
        "services_revenue": h(historical, inc, "services_net_sales"),
        "cash": h(historical, bal, "cash_and_cash_equivalents"),
        "marketable_securities": h(historical, bal, "current_marketable_securities") + h(historical, bal, "noncurrent_marketable_securities"),
        "ppe": h(historical, bal, "property_plant_and_equipment_net"),
        "apic": h(historical, bal, "common_stock_and_additional_paid_in_capital"),
        "accumulated_deficit": h(historical, bal, "accumulated_deficit"),
        "aoci": h(historical, bal, "accumulated_other_comprehensive_loss"),
        "shares": 14773.260,  # period-end issued/outstanding shares, Form 10-K p.31
    }

    rows: list[dict[str, float]] = []
    checks: list[str] = []
    for index, year in enumerate(YEARS):
        products_revenue = prior["products_revenue"] * (1 + ASSUMPTIONS["products_growth"][index])
        services_revenue = prior["services_revenue"] * (1 + ASSUMPTIONS["services_growth"][index])
        total_revenue = products_revenue + services_revenue
        products_cost = products_revenue * (1 - ASSUMPTIONS["products_gross_margin"][index])
        services_cost = services_revenue * (1 - ASSUMPTIONS["services_gross_margin"][index])
        cost_of_sales = products_cost + services_cost
        gross_profit = total_revenue - cost_of_sales
        rnd = total_revenue * ASSUMPTIONS["rnd_percent_revenue"][index]
        sga = total_revenue * ASSUMPTIONS["sga_percent_revenue"][index]
        operating_income = gross_profit - rnd - sga
        interest_and_other = total_revenue * drivers["net_other_pct"]
        pretax_income = operating_income + interest_and_other
        income_tax = pretax_income * ASSUMPTIONS["tax_rate"][index]
        net_income = pretax_income - income_tax
        diluted_shares = prior["shares"] * (1 - ASSUMPTIONS["diluted_share_decline"][index])
        diluted_eps = net_income / diluted_shares

        da = total_revenue * ASSUMPTIONS["da_percent_revenue"][index]
        sbc = total_revenue * ASSUMPTIONS["sbc_percent_revenue"][index]
        capex = total_revenue * ASSUMPTIONS["capex_percent_revenue"][index]
        accounts_receivable = total_revenue * drivers["ar_days"] / 365
        vendor_receivables = total_revenue * drivers["vendor_ar_days"] / 365
        inventory = cost_of_sales * drivers["inventory_days"] / 365
        accounts_payable = cost_of_sales * drivers["ap_days"] / 365
        other_current_assets = total_revenue * drivers["other_current_assets_pct"]
        other_current_liabilities = total_revenue * drivers["other_current_liabilities_pct"]
        deferred_revenue = total_revenue * drivers["deferred_revenue_pct"]
        other_noncurrent_assets = total_revenue * drivers["other_noncurrent_assets_pct"]
        other_noncurrent_liabilities = total_revenue * drivers["other_noncurrent_liabilities_pct"]
        current_lease_liabilities_memo = total_revenue * drivers["current_lease_liabilities_pct"]
        noncurrent_lease_liabilities_memo = total_revenue * drivers["noncurrent_lease_liabilities_pct"]
        ppe = prior["ppe"] + capex - da
        cash = max(ASSUMPTIONS["minimum_cash"], total_revenue * ASSUMPTIONS["cash_percent_revenue"][index])
        commercial_paper = h(historical, bal, "commercial_paper")
        current_term_debt = h(historical, bal, "current_term_debt")
        noncurrent_term_debt = h(historical, bal, "noncurrent_term_debt")
        dividends = net_income * ASSUMPTIONS["dividend_payout"][index]
        buybacks = net_income * ASSUMPTIONS["buyback_payout"][index]
        apic = prior["apic"] + sbc
        accumulated_deficit = prior["accumulated_deficit"] + net_income - dividends - buybacks
        aoci = prior["aoci"]
        shareholders_equity = apic + accumulated_deficit + aoci
        total_current_liabilities = accounts_payable + other_current_liabilities + deferred_revenue + commercial_paper + current_term_debt
        total_noncurrent_liabilities = noncurrent_term_debt + other_noncurrent_liabilities
        total_liabilities = total_current_liabilities + total_noncurrent_liabilities

        # Explicit cash-management policy: securities absorb surplus/shortfall after all
        # separately forecast operating accounts, financing, equity, and target cash.
        marketable_securities = (
            total_liabilities
            + shareholders_equity
            - cash
            - accounts_receivable
            - vendor_receivables
            - inventory
            - other_current_assets
            - ppe
            - other_noncurrent_assets
        )
        if marketable_securities < 0:
            raise AssertionError(f"FAIL — FY{year} marketable securities are negative: {marketable_securities:,.1f}")
        total_current_assets = cash + marketable_securities + accounts_receivable + vendor_receivables + inventory + other_current_assets
        total_noncurrent_assets = ppe + other_noncurrent_assets
        total_assets = total_current_assets + total_noncurrent_assets

        change = lambda key, current: current - prior[key]
        change_ar = change("accounts_receivable", accounts_receivable) if "accounts_receivable" in prior else accounts_receivable - h(historical, bal, "accounts_receivable_net")
        change_vendor_ar = change("vendor_receivables", vendor_receivables) if "vendor_receivables" in prior else vendor_receivables - h(historical, bal, "vendor_non_trade_receivables")
        change_inventory = change("inventory", inventory) if "inventory" in prior else inventory - h(historical, bal, "inventories")
        change_other_current_assets = change("other_current_assets", other_current_assets) if "other_current_assets" in prior else other_current_assets - h(historical, bal, "other_current_assets")
        change_ap = change("accounts_payable", accounts_payable) if "accounts_payable" in prior else accounts_payable - h(historical, bal, "accounts_payable")
        change_other_current_liabilities = change("other_current_liabilities", other_current_liabilities) if "other_current_liabilities" in prior else other_current_liabilities - h(historical, bal, "other_current_liabilities")
        change_deferred_revenue = change("deferred_revenue", deferred_revenue) if "deferred_revenue" in prior else deferred_revenue - h(historical, bal, "deferred_revenue")
        change_other_noncurrent_liabilities = change("other_noncurrent_liabilities", other_noncurrent_liabilities) if "other_noncurrent_liabilities" in prior else other_noncurrent_liabilities - h(historical, bal, "other_noncurrent_liabilities")
        change_other_noncurrent_assets = change("other_noncurrent_assets", other_noncurrent_assets) if "other_noncurrent_assets" in prior else other_noncurrent_assets - h(historical, bal, "other_noncurrent_assets")
        change_marketable_securities = marketable_securities - prior["marketable_securities"]
        cfo = net_income + da + sbc - change_ar - change_vendor_ar - change_inventory - change_other_current_assets + change_ap + change_other_current_liabilities + change_deferred_revenue + change_other_noncurrent_liabilities
        other_investing = -change_other_noncurrent_assets
        securities_investing = -change_marketable_securities
        cfi = -capex + other_investing + securities_investing
        debt_issuance_repayment = 0.0
        other_financing = 0.0
        cff = -dividends - buybacks + debt_issuance_repayment + other_financing
        net_change_cash = cfo + cfi + cff
        ending_cash_from_cfs = prior["cash"] + net_change_cash

        row = {
            "year": float(year), "products_revenue": products_revenue, "services_revenue": services_revenue,
            "total_revenue": total_revenue, "products_cost_of_sales": products_cost,
            "services_cost_of_sales": services_cost, "cost_of_sales": cost_of_sales,
            "gross_profit": gross_profit, "rnd": rnd, "sga": sga, "operating_income": operating_income,
            "interest_and_other_income_expense": interest_and_other, "pretax_income": pretax_income,
            "income_tax_expense": income_tax, "net_income": net_income, "diluted_shares": diluted_shares,
            "diluted_eps": diluted_eps, "cash_and_cash_equivalents": cash,
            "marketable_securities": marketable_securities, "accounts_receivable_net": accounts_receivable,
            "vendor_non_trade_receivables": vendor_receivables, "inventory": inventory,
            "other_current_assets": other_current_assets, "total_current_assets": total_current_assets,
            "ppe_net": ppe, "other_noncurrent_assets": other_noncurrent_assets,
            "total_noncurrent_assets": total_noncurrent_assets, "total_assets": total_assets,
            "accounts_payable": accounts_payable, "other_current_liabilities": other_current_liabilities,
            "current_lease_liabilities_memo": current_lease_liabilities_memo,
            "deferred_revenue": deferred_revenue, "commercial_paper": commercial_paper,
            "current_term_debt": current_term_debt, "total_current_liabilities": total_current_liabilities,
            "noncurrent_term_debt": noncurrent_term_debt, "other_noncurrent_liabilities": other_noncurrent_liabilities,
            "noncurrent_lease_liabilities_memo": noncurrent_lease_liabilities_memo,
            "total_noncurrent_liabilities": total_noncurrent_liabilities, "total_liabilities": total_liabilities,
            "common_stock_and_apic": apic, "accumulated_deficit": accumulated_deficit, "aoci": aoci,
            "total_shareholders_equity": shareholders_equity,
            "net_income_cfs": net_income, "depreciation_and_amortization": da,
            "share_based_compensation": sbc, "change_in_accounts_receivable": -change_ar,
            "change_in_vendor_non_trade_receivables": -change_vendor_ar, "change_in_inventory": -change_inventory,
            "change_in_other_current_assets": -change_other_current_assets,
            "change_in_accounts_payable": change_ap, "change_in_other_current_liabilities": change_other_current_liabilities,
            "change_in_deferred_revenue": change_deferred_revenue,
            "change_in_other_noncurrent_liabilities": change_other_noncurrent_liabilities,
            "cash_from_operations": cfo, "capital_expenditures": -capex,
            "other_investing_cash_flow": other_investing, "net_market_securities_investing_cash_flow": securities_investing,
            "cash_from_investing": cfi, "debt_issuance_repayment": debt_issuance_repayment,
            "dividends_paid": -dividends, "share_repurchases": -buybacks,
            "other_financing_cash_flow": other_financing, "cash_from_financing": cff,
            "net_change_in_cash": net_change_cash, "ending_cash_from_cash_flow": ending_cash_from_cfs,
        }
        validate_year(row)
        checks.append(f"FY{year}: PASS — balance sheet and cash-flow reconciliation")
        rows.append(row)
        prior = {
            **prior, "products_revenue": products_revenue, "services_revenue": services_revenue, "cash": cash,
            "marketable_securities": marketable_securities, "ppe": ppe, "apic": apic,
            "accumulated_deficit": accumulated_deficit, "aoci": aoci, "shares": diluted_shares,
            "accounts_receivable": accounts_receivable, "vendor_receivables": vendor_receivables,
            "inventory": inventory, "other_current_assets": other_current_assets, "accounts_payable": accounts_payable,
            "other_current_liabilities": other_current_liabilities, "deferred_revenue": deferred_revenue,
            "other_noncurrent_assets": other_noncurrent_assets, "other_noncurrent_liabilities": other_noncurrent_liabilities,
        }
    return rows, checks


def validate_year(row: dict[str, float]) -> None:
    year = int(row["year"])
    fail_if_not_close(f"FY{year} revenue subtotal", row["products_revenue"] + row["services_revenue"], row["total_revenue"])
    fail_if_not_close(f"FY{year} gross profit", row["total_revenue"] - row["cost_of_sales"], row["gross_profit"])
    fail_if_not_close(f"FY{year} operating income", row["gross_profit"] - row["rnd"] - row["sga"], row["operating_income"])
    fail_if_not_close(f"FY{year} pretax income", row["operating_income"] + row["interest_and_other_income_expense"], row["pretax_income"])
    fail_if_not_close(f"FY{year} net income", row["pretax_income"] - row["income_tax_expense"], row["net_income"])
    fail_if_not_close(f"FY{year} balance sheet", row["total_assets"], row["total_liabilities"] + row["total_shareholders_equity"])
    fail_if_not_close(f"FY{year} cash reconciliation", row["ending_cash_from_cash_flow"], row["cash_and_cash_equivalents"])
    if row["diluted_shares"] <= 0:
        raise AssertionError(f"FAIL — FY{year} diluted shares are zero or negative")
    if row["cash_and_cash_equivalents"] < ASSUMPTIONS["minimum_cash"] - TOLERANCE:
        raise AssertionError(f"FAIL — FY{year} cash is below the documented minimum")
    if row["marketable_securities"] < 0 or row["inventory"] < 0 or row["ppe_net"] < 0:
        raise AssertionError(f"FAIL — FY{year} has an economically implausible negative balance-sheet account")


def write_statement(path: Path, rows: list[dict[str, float]], columns: list[tuple[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["line_item", *[f"FY{int(row['year'])}E" for row in rows]])
        for label, key in columns:
            writer.writerow([label, *[f"{row[key]:.3f}" for row in rows]])


def write_outputs(rows: list[dict[str, float]], checks: list[str]) -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    write_statement(OUTPUT_DIR / "income_statement_fy2026_fy2030.csv", rows, [
        ("Products revenue", "products_revenue"), ("Services revenue", "services_revenue"),
        ("Total revenue", "total_revenue"), ("Products cost of sales", "products_cost_of_sales"),
        ("Services cost of sales", "services_cost_of_sales"), ("Total cost of sales", "cost_of_sales"),
        ("Gross profit", "gross_profit"), ("R&D", "rnd"), ("SG&A", "sga"),
        ("Operating income", "operating_income"), ("Interest and other income/(expense), net", "interest_and_other_income_expense"),
        ("Pretax income", "pretax_income"), ("Income tax expense", "income_tax_expense"),
        ("Net income", "net_income"), ("Diluted shares (millions)", "diluted_shares"), ("Diluted EPS ($)", "diluted_eps"),
    ])
    write_statement(OUTPUT_DIR / "balance_sheet_fy2026_fy2030.csv", rows, [
        ("Cash and cash equivalents", "cash_and_cash_equivalents"), ("Marketable securities", "marketable_securities"),
        ("Accounts receivable, net", "accounts_receivable_net"), ("Vendor non-trade receivables", "vendor_non_trade_receivables"),
        ("Inventory", "inventory"), ("Other current assets", "other_current_assets"), ("Total current assets", "total_current_assets"),
        ("PP&E, net", "ppe_net"), ("Other non-current assets", "other_noncurrent_assets"),
        ("Total non-current assets", "total_noncurrent_assets"), ("Total assets", "total_assets"),
        ("Accounts payable", "accounts_payable"), ("Other current liabilities", "other_current_liabilities"),
        ("Current lease liabilities (memo; included in other current liabilities)", "current_lease_liabilities_memo"),
        ("Deferred revenue", "deferred_revenue"), ("Commercial paper", "commercial_paper"), ("Current term debt", "current_term_debt"),
        ("Total current liabilities", "total_current_liabilities"), ("Non-current term debt", "noncurrent_term_debt"),
        ("Other non-current liabilities", "other_noncurrent_liabilities"),
        ("Non-current lease liabilities (memo; included in other non-current liabilities)", "noncurrent_lease_liabilities_memo"),
        ("Total liabilities", "total_liabilities"),
        ("Common stock and APIC", "common_stock_and_apic"), ("Accumulated deficit", "accumulated_deficit"),
        ("AOCI", "aoci"), ("Total shareholders equity", "total_shareholders_equity"),
        ("Total liabilities and equity", "total_assets"),
    ])
    write_statement(OUTPUT_DIR / "cash_flow_statement_fy2026_fy2030.csv", rows, [
        ("Net income", "net_income_cfs"), ("Depreciation and amortization", "depreciation_and_amortization"),
        ("Share-based compensation", "share_based_compensation"), ("Change in accounts receivable", "change_in_accounts_receivable"),
        ("Change in vendor non-trade receivables", "change_in_vendor_non_trade_receivables"), ("Change in inventory", "change_in_inventory"),
        ("Change in other current assets", "change_in_other_current_assets"), ("Change in accounts payable", "change_in_accounts_payable"),
        ("Change in other current liabilities", "change_in_other_current_liabilities"), ("Change in deferred revenue", "change_in_deferred_revenue"),
        ("Change in other non-current liabilities", "change_in_other_noncurrent_liabilities"), ("Cash from operations", "cash_from_operations"),
        ("Capital expenditures", "capital_expenditures"), ("Other investing cash flow", "other_investing_cash_flow"),
        ("Net marketable-securities investing cash flow", "net_market_securities_investing_cash_flow"), ("Cash from investing", "cash_from_investing"),
        ("Debt issuance/(repayment)", "debt_issuance_repayment"), ("Dividends paid", "dividends_paid"),
        ("Share repurchases", "share_repurchases"), ("Other financing cash flow", "other_financing_cash_flow"),
        ("Cash from financing", "cash_from_financing"), ("Net change in cash", "net_change_in_cash"),
        ("Ending cash", "ending_cash_from_cash_flow"),
    ])
    with (OUTPUT_DIR / "reconciliation_report.md").open("w", encoding="utf-8") as output:
        output.write("# FY2026–FY2030 reconciliation report\n\nAll monetary values are USD millions. Generated by `src/build_proforma.py`.\n\n")
        for check in checks:
            output.write(f"- {check}\n")
        output.write("\nAll forecast-year checks passed. The model also ran the unchanged FY2025 base-year reconciliation before forecasting.\n")
    with (OUTPUT_DIR / "forecast_summary.md").open("w", encoding="utf-8") as output:
        output.write("# Apple base-case forecast summary\n\n")
        output.write("This is a student-assumption scenario, not management guidance or investment advice. It contains no DCF or valuation.\n\n")
        output.write("| Fiscal year | Revenue ($m) | Operating income ($m) | Net income ($m) | Diluted EPS ($) | Ending cash ($m) | Marketable securities ($m) |\n")
        output.write("|---|---:|---:|---:|---:|---:|---:|\n")
        for row in rows:
            output.write(f"| FY{int(row['year'])}E | {row['total_revenue']:,.1f} | {row['operating_income']:,.1f} | {row['net_income']:,.1f} | {row['diluted_eps']:.2f} | {row['cash_and_cash_equivalents']:,.1f} | {row['marketable_securities']:,.1f} |\n")
        output.write("\nThe model holds gross debt constant, maintains cash at the higher of $35,934m or 8% of revenue, and explicitly sweeps residual liquidity into or out of marketable securities. See `docs/forecast_drivers.md` for limitations and challenges.\n")


if __name__ == "__main__":
    reconcile_base_year()
    forecast_rows, forecast_checks = build_model()
    write_outputs(forecast_rows, forecast_checks)
    print("FY2025 base-year reconciliation: PASS")
    for result in forecast_checks:
        print(result)
    print("Outputs saved to Project-1-Apple/outputs.")
