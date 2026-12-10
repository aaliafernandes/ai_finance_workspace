"""Validate FY2025 Apple historical data against published statement totals.

Educational coursework only; not investment advice. Values are USD millions.
This script reads the structured historical CSV and does not write or alter files.
"""

from __future__ import annotations

import csv
from pathlib import Path


TOLERANCE = 0.5
DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "processed" / "aapl_fy2025_historical.csv"


def load_data() -> dict[tuple[str, str], float]:
    """Load statement values keyed by (statement, line item)."""
    values: dict[tuple[str, str], float] = {}
    with DATA_FILE.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            key = (row["statement"], row["line_item"])
            if key in values:
                raise AssertionError(f"Duplicate historical-data key: {key}")
            values[key] = float(row["value_usd_millions"])
    return values


def value(values: dict[tuple[str, str], float], statement: str, line_item: str) -> float:
    """Return a required value with a direct missing-data error."""
    key = (statement, line_item)
    if key not in values:
        raise AssertionError(f"Missing required historical input: {statement}.{line_item}")
    return values[key]


def assert_reconciles(name: str, calculated: float, published: float) -> None:
    """Fail clearly when a published total does not reconcile within display rounding."""
    difference = calculated - published
    if abs(difference) > TOLERANCE:
        raise AssertionError(
            f"FAIL — {name}: calculated {calculated:,.1f}, published {published:,.1f}, "
            f"difference {difference:,.1f} USD millions"
        )
    print(f"PASS — {name}: {calculated:,.1f} USD millions")


def reconcile() -> None:
    """Run income-statement, balance-sheet, and cash-flow reconciliations."""
    data = load_data()
    inc = "income_statement"
    bal = "balance_sheet"
    cfs = "cash_flow"

    assert_reconciles(
        "net sales", value(data, inc, "products_net_sales") + value(data, inc, "services_net_sales"),
        value(data, inc, "total_net_sales"),
    )
    assert_reconciles(
        "cost of sales", value(data, inc, "products_cost_of_sales") + value(data, inc, "services_cost_of_sales"),
        value(data, inc, "total_cost_of_sales"),
    )
    assert_reconciles("gross margin", value(data, inc, "total_net_sales") - value(data, inc, "total_cost_of_sales"), value(data, inc, "gross_margin"))
    assert_reconciles("operating expenses", value(data, inc, "research_and_development") + value(data, inc, "selling_general_and_administrative"), value(data, inc, "total_operating_expenses"))
    assert_reconciles("operating income", value(data, inc, "gross_margin") - value(data, inc, "total_operating_expenses"), value(data, inc, "operating_income"))
    assert_reconciles("income before taxes", value(data, inc, "operating_income") + value(data, inc, "other_income_expense_net"), value(data, inc, "income_before_taxes"))
    assert_reconciles("net income", value(data, inc, "income_before_taxes") - value(data, inc, "provision_for_income_taxes"), value(data, inc, "net_income"))

    current_assets = sum(value(data, bal, line) for line in ("cash_and_cash_equivalents", "current_marketable_securities", "accounts_receivable_net", "vendor_non_trade_receivables", "inventories", "other_current_assets"))
    assert_reconciles("total current assets", current_assets, value(data, bal, "total_current_assets"))
    noncurrent_assets = sum(value(data, bal, line) for line in ("noncurrent_marketable_securities", "property_plant_and_equipment_net", "other_noncurrent_assets"))
    assert_reconciles("total non-current assets", noncurrent_assets, value(data, bal, "total_noncurrent_assets"))
    assert_reconciles("total assets", value(data, bal, "total_current_assets") + value(data, bal, "total_noncurrent_assets"), value(data, bal, "total_assets"))
    current_liabilities = sum(value(data, bal, line) for line in ("accounts_payable", "other_current_liabilities", "deferred_revenue", "commercial_paper", "current_term_debt"))
    assert_reconciles("total current liabilities", current_liabilities, value(data, bal, "total_current_liabilities"))
    assert_reconciles("total non-current liabilities", value(data, bal, "noncurrent_term_debt") + value(data, bal, "other_noncurrent_liabilities"), value(data, bal, "total_noncurrent_liabilities"))
    assert_reconciles("total liabilities", value(data, bal, "total_current_liabilities") + value(data, bal, "total_noncurrent_liabilities"), value(data, bal, "total_liabilities"))
    assert_reconciles("shareholders equity", sum(value(data, bal, line) for line in ("common_stock_and_additional_paid_in_capital", "accumulated_deficit", "accumulated_other_comprehensive_loss")), value(data, bal, "total_shareholders_equity"))
    assert_reconciles("balance sheet", value(data, bal, "total_assets"), value(data, bal, "total_liabilities") + value(data, bal, "total_shareholders_equity"))

    operating_cash_flow = sum(value(data, cfs, line) for line in ("net_income", "depreciation_and_amortization", "share_based_compensation_expense", "other_operating_adjustments", "change_in_accounts_receivable_net", "change_in_vendor_non_trade_receivables", "change_in_inventories", "change_in_other_assets", "change_in_accounts_payable", "change_in_other_liabilities"))
    assert_reconciles("cash from operating activities", operating_cash_flow, value(data, cfs, "cash_generated_by_operating_activities"))
    investing_cash_flow = sum(value(data, cfs, line) for line in ("purchases_of_marketable_securities", "proceeds_from_maturities_of_marketable_securities", "proceeds_from_sales_of_marketable_securities", "capital_expenditures", "other_investing_cash_flow"))
    assert_reconciles("cash from investing activities", investing_cash_flow, value(data, cfs, "cash_generated_by_investing_activities"))
    financing_cash_flow = sum(value(data, cfs, line) for line in ("payments_for_taxes_related_to_net_share_settlement", "dividends_paid", "repurchases_of_common_stock", "proceeds_from_issuance_of_term_debt_net", "repayments_of_term_debt", "net_commercial_paper_cash_flow", "other_financing_cash_flow"))
    assert_reconciles("cash from financing activities", financing_cash_flow, value(data, cfs, "cash_used_in_financing_activities"))
    assert_reconciles("net change in cash", value(data, cfs, "cash_generated_by_operating_activities") + value(data, cfs, "cash_generated_by_investing_activities") + value(data, cfs, "cash_used_in_financing_activities"), value(data, cfs, "increase_in_cash_cash_equivalents_and_restricted_cash"))
    assert_reconciles("cash roll-forward", value(data, cfs, "beginning_cash_cash_equivalents_and_restricted_cash") + value(data, cfs, "increase_in_cash_cash_equivalents_and_restricted_cash"), value(data, cfs, "ending_cash_cash_equivalents_and_restricted_cash"))
    assert_reconciles("ending cash to balance sheet", value(data, cfs, "ending_cash_cash_equivalents_and_restricted_cash"), value(data, bal, "cash_and_cash_equivalents"))


if __name__ == "__main__":
    reconcile()
    print("\nAll FY2025 base-year reconciliation checks passed.")
