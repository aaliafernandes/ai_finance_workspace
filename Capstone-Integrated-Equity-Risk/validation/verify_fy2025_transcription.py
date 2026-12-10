"""Compare saved historical CSV with separately transcribed SEC statement values.

Source: Apple FY2025 10-K pp.29,31,33, filed 2025-10-31; reviewed 2026-12-10.
Figures USD millions. Both this reference and the input are manual transcriptions;
this verifies agreement, not independent human review or the provider's accuracy.
"""
import csv
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = {
 'income_statement': {
  'products_net_sales':307003, 'services_net_sales':109158, 'total_net_sales':416161,
  'products_cost_of_sales':194116, 'services_cost_of_sales':26844, 'total_cost_of_sales':220960,
  'gross_margin':195201, 'research_and_development':34550, 'selling_general_and_administrative':27601,
  'total_operating_expenses':62151, 'operating_income':133050, 'other_income_expense_net':-321,
  'income_before_taxes':132729, 'provision_for_income_taxes':20719, 'net_income':112010},
 'balance_sheet': {
  'cash_and_cash_equivalents':35934, 'current_marketable_securities':18763, 'accounts_receivable_net':39777,
  'vendor_non_trade_receivables':33180, 'inventories':5718, 'other_current_assets':14585,
  'total_current_assets':147957, 'noncurrent_marketable_securities':77723, 'property_plant_and_equipment_net':49834,
  'other_noncurrent_assets':83727, 'total_noncurrent_assets':211284, 'total_assets':359241,
  'accounts_payable':69860, 'other_current_liabilities':66387, 'deferred_revenue':9055,
  'commercial_paper':7979, 'current_term_debt':12350, 'total_current_liabilities':165631,
  'noncurrent_term_debt':78328, 'other_noncurrent_liabilities':41549, 'total_noncurrent_liabilities':119877,
  'total_liabilities':285508, 'common_stock_and_additional_paid_in_capital':93568, 'accumulated_deficit':-14264,
  'accumulated_other_comprehensive_loss':-5571, 'total_shareholders_equity':73733,
  'total_liabilities_and_shareholders_equity':359241},
 'cash_flow': {
  'beginning_cash_cash_equivalents_and_restricted_cash':29943, 'net_income':112010,
  'depreciation_and_amortization':11698, 'share_based_compensation_expense':12863,
  'other_operating_adjustments':-89, 'change_in_accounts_receivable_net':-6682,
  'change_in_vendor_non_trade_receivables':-347, 'change_in_inventories':1400,
  'change_in_other_assets':-9197, 'change_in_accounts_payable':902, 'change_in_other_liabilities':-11076,
  'cash_generated_by_operating_activities':111482, 'purchases_of_marketable_securities':-24407,
  'proceeds_from_maturities_of_marketable_securities':40907, 'proceeds_from_sales_of_marketable_securities':12890,
  'capital_expenditures':-12715, 'other_investing_cash_flow':-1480, 'cash_generated_by_investing_activities':15195,
  'payments_for_taxes_related_to_net_share_settlement':-5960, 'dividends_paid':-15421,
  'repurchases_of_common_stock':-90711, 'proceeds_from_issuance_of_term_debt_net':4481,
  'repayments_of_term_debt':-10932, 'net_commercial_paper_cash_flow':-2032, 'other_financing_cash_flow':-111,
  'cash_used_in_financing_activities':-120686, 'increase_in_cash_cash_equivalents_and_restricted_cash':5991,
  'ending_cash_cash_equivalents_and_restricted_cash':35934}}

with (ROOT / 'data/processed/aapl_fy2025_historical.csv').open(encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
observed = {(r['statement'], r['line_item']): Decimal(r['value_usd_millions']) for r in rows}
expected = {(statement, key): Decimal(value) for statement, values in REFERENCE.items() for key, value in values.items()}
assert len(observed) == len(rows), 'duplicate input key'
assert observed.keys() == expected.keys(), 'unexpected or missing rows'
assert observed == expected, 'statement value mismatch'
assert all(r['source_id'] == 'AAPL-2025-10K' and '2025' in r['fiscal_period'] for r in rows)
print(f'PASS: {len(rows)} copied FY2025 statement rows agree with separately transcribed 10-K figures, USD millions.')
print('Both transcriptions were AI-assisted; this does not constitute independent human source verification.')
