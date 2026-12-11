"""Committee-facing historical valuation and scenario review; not investment advice."""
import json
import sys
from pathlib import Path
import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from manual_ai_workflow import compare
from integrated import PRICE, DOWNSIDE, calculate, portfolio

st.set_page_config(page_title='Equity decision system', layout='wide')
APPROVED = [34.5, 34.3, 34.0, 34.0, 33.5]
SOURCE = (ROOT / 'data/raw/apple-fy2025-margin-excerpt.txt').read_text(encoding='utf-8').strip()


def reset():
    for key in ('ref_price', 'raw_ai', 'verified', 'approved', 'review_result', 'review_inputs', *(f'margin_{i}' for i in range(5))):
        st.session_state.pop(key, None)


def load_evidence(path):
    st.session_state['raw_ai'] = (ROOT / path).read_text(encoding='utf-8')
    st.session_state['verified'] = False
    st.session_state['approved'] = False
    st.session_state.pop('review_result', None)
    st.session_state.pop('review_inputs', None)


def stop_detail(exc):
    """Keep one STOP label when a lower layer already supplied one."""
    message = str(exc).strip()
    if message.upper().startswith('STOP:'):
        message = message[5:].strip()
    return message


st.title('Integrated Equity Valuation and Portfolio Risk Decision System')
st.write('**AI use:** I used ChatGPT for planning, explanations and review; Codex for development; and Purdue GenAI Studio and Claude for the evidence comparison documented in the AI record.')
st.write('**Ownership and purpose:** I own the analysis and decisions. This educational project is not investment advice.')
st.warning('Historical analysis: evidence readiness is UNVERIFIED. The committee recommendation is conditional; no execution or system approval is implied.')
st.sidebar.header('Controls')
st.sidebar.button('Reset to approved case', on_click=reset)
price = st.sidebar.number_input('Portfolio reference price (USD/share)', min_value=0.01, value=PRICE, step=0.01, key='ref_price')
st.sidebar.caption('The valuation uses USD 269.05 per share. A different portfolio price stops the calculation until reconciled.')

try:
    base = calculate()
    before = calculate(DOWNSIDE)
    portfolio(base['per_share'], before['per_share'], price=price, valuation_price=PRICE, evidence=False)
except (ValueError, TypeError) as exc:
    st.error(f'STOP: {stop_detail(exc)}. Reconcile the shared input or reset before viewing results.')
    st.stop()

approved_overrides = dict(DOWNSIDE)
approved_overrides['products_gross_margin'] = [x / 100 for x in APPROVED]
reviewed = calculate(approved_overrides)
risk = portfolio(base['per_share'], reviewed['per_share'], evidence=False)

overview, valuation, ai, sources = st.tabs(['Committee overview', 'Valuation & sensitivity', 'AI evidence review', 'Sources & limitations'])
with overview:
    st.subheader('Mandate and decision context')
    st.write('The hypothetical portfolio is USD 10 million: an existing USD 200,000 Apple position (2%) and 98% cash. The maximum direct Apple allocation is 5%; the minimum base-case margin of safety is 15%; and the scenario-loss budget is 0.5% of initial portfolio value (USD 50,000).')
    st.write('The investment horizon is five years. The downside is a separate immediate hypothetical repricing to downside intrinsic value; cash earns 0% in that scenario.')
    st.subheader('Separate decision checks')
    a, b, c = st.columns(3)
    if risk['gate'] == 'FAIL':
        a.error('Valuation eligibility: FAIL')
    else:
        a.success('Valuation eligibility: PASS')
    if risk['risk_status'] == 'FAIL':
        b.error('Scenario risk compliance: FAIL')
    else:
        b.success('Scenario risk compliance: PASS')
    c.warning('Evidence readiness: UNVERIFIED')
    st.write(f"Additional-purchase eligibility: **{risk['purchase_eligibility']}**. Committee assessment: **CONDITIONAL**; evidence limits and committee approval remain necessary. A failed purchase gate does not prevent a decision to freeze or reduce a holding.")
    st.subheader('Approved historical scenario · November 3, 2025')
    r1 = st.columns(4)
    r1[0].metric('Reference price', f'USD {PRICE:.2f}/share')
    r1[1].metric('Base valuation', f"USD {base['per_share']:.2f}/share")
    r1[2].metric('Reviewed downside valuation', f"USD {reviewed['per_share']:.2f}/share")
    r1[3].metric('Margin of safety', f"{risk['margin_of_safety']:.2%}")
    r2 = st.columns(4)
    r2[0].metric('Existing position scenario loss', f"USD {risk['existing_loss_dollars']:,.0f}")
    r2[1].metric('Maximum permitted allocation', f"{risk['max_weight']:.3%}")
    r2[2].metric('Hypothetical reduction', f"USD {risk['reduction_dollars']:,.0f}")
    r2[3].metric('Permitted additional purchase', f"USD {risk['additional_dollars']:,.0f}")
    st.caption('The allocation is the smaller of the risk limit and 5% concentration cap. The reduction is conditional and excludes costs and taxes.')
    st.subheader('Reference price and valuations · USD per share')
    valuation_chart = pd.DataFrame({'Case': ['Historical reference', 'Base valuation', 'Reviewed downside'], 'USD per share': [PRICE, base['per_share'], reviewed['per_share']]})
    st.altair_chart(alt.Chart(valuation_chart).mark_bar(size=22).encode(x=alt.X('USD per share:Q', title='USD per share', axis=alt.Axis(tickCount=4, grid=False)), y=alt.Y('Case:N', sort=None, title=None), color=alt.Color('Case:N', legend=None), tooltip=['Case', alt.Tooltip('USD per share:Q', format='.2f')]).properties(height=180), width='stretch')
    st.caption('As of November 3, 2025; source: Apple filing and historical-price record; DCF values are modeled assumptions.')
    st.subheader('Scenario loss compared with budget · USD')
    loss_chart = pd.DataFrame({'Measure': ['Existing position scenario loss', 'Portfolio loss budget'], 'USD': [risk['existing_loss_dollars'], 50000]})
    st.altair_chart(alt.Chart(loss_chart).mark_bar(size=22).encode(x=alt.X('USD:Q', title='USD', axis=alt.Axis(tickCount=4, grid=False, format='~s')), y=alt.Y('Measure:N', sort=None, title=None), color=alt.Color('Measure:N', legend=None), tooltip=['Measure', alt.Tooltip('USD:Q', format=',.0f')]).properties(height=150), width='stretch')
    st.caption('Immediate hypothetical repricing of the existing 2% position; 0% cash return. This is not a probability or maximum possible loss.')
    st.info('My approved recommendation is to freeze purchases and conditionally reduce the position, deferring execution pending evidence and committee approval; I recommend revising the system before decision use.')
    saved = json.loads((ROOT / 'outputs/ai-reviewed-comparison.json').read_text(encoding='utf-8'))
    export = {'context': 'Approved historical scenario; no trade execution or system approval',
              'current_risk_and_purchase_status': risk, 'original_saved_comparison': saved}
    st.download_button('Download approved scenario results (JSON)', json.dumps(export, indent=2), file_name='approved-scenario-results.json', mime='application/json')

with valuation:
    st.subheader('Corporate valuation')
    m1, m2, m3 = st.columns(3)
    m1.metric('Base intrinsic value', f"USD {base['per_share']:.2f}/share")
    m2.metric('Downside before AI-reviewed stress', f"USD {before['per_share']:.2f}/share")
    m3.metric('Downside after approved stress', f"USD {reviewed['per_share']:.2f}/share")
    st.write('Forecast FY2026–FY2030 FCFF is discounted at a calculated WACC of {:.2%}. The perpetuity uses 2.5% growth and 15% incremental ROIC, implying a 16.67% normalized reinvestment rate.'.format(base['wacc']))
    st.write('Other assumptions: 15% normalized tax; beta 1.20; 4.50% pretax debt-cost proxy; 1% incremental dilution; and an operating-liquidity reserve of 8% of FY2025 revenue. Book debt is a market-value proxy. These are judgments, not verified future outcomes.')
    st.write('FY2031 normalized operating profit is reduced by growth / ROIC before terminal value is calculated. FY2030 explicit cash flow is not deducted twice. The immediate transition and terminal-value dependence remain material limitations.')
    st.warning('Finance-lease limitation: the existing values exclude USD 1.230 billion of finance-lease liabilities from financial debt and do not separately reconcile finance-lease reinvestment. A partial debt-and-WACC sensitivity is not a complete accounting correction; the approved valuations remain unchanged.')
    st.write('Sensitivity calculations, holding other inputs fixed:')
    sensitivity = pd.read_csv(ROOT / 'outputs/phase-3-sensitivities.csv')
    case_labels = {'base': 'Base', 'wacc_8pct': 'WACC 8%', 'wacc_10pct': 'WACC 10%',
                   'terminal_1_5pct': 'Terminal growth 1.5%', 'terminal_3pct': 'Terminal growth 3%',
                   'terminal_roic_10pct': 'Terminal ROIC 10%', 'terminal_roic_20pct': 'Terminal ROIC 20%',
                   'reserve_zero': 'No operating reserve', 'reserve_all_cash': 'Reserve all cash',
                   'dilution_zero': 'No incremental dilution', 'dilution_2pct': 'Dilution 2%',
                   'downside_products_growth': 'Downside product growth', 'downside_services_growth': 'Downside services growth',
                   'downside_products_gross_margin': 'Downside product gross margin', 'downside_services_gross_margin': 'Downside services gross margin',
                   'downside_rnd_percent_revenue': 'Downside R&D / revenue', 'downside_sga_percent_revenue': 'Downside SG&A / revenue',
                   'downside_da_percent_revenue': 'Downside D&A / revenue', 'downside_capex_percent_revenue': 'Downside capex / revenue',
                   'downside_joint': 'Combined downside operating drivers'}
    sensitivity['case'] = sensitivity['case'].map(lambda x: case_labels.get(x, x.replace('_', ' ').title()))
    sensitivity['value_usd_per_share'] = sensitivity['value_usd_per_share'].map(lambda x: f'USD {x:,.2f}')
    sensitivity['enterprise_usd_m'] = sensitivity['enterprise_usd_m'].map(lambda x: f'USD {x:,.0f} million')
    sensitivity['wacc'] = sensitivity['wacc'].map(lambda x: f'{x:.2%}')
    sensitivity['terminal_growth'] = sensitivity['terminal_growth'].map(lambda x: f'{x:.2%}')
    sensitivity['terminal_roic'] = sensitivity['terminal_roic'].map(lambda x: f'{x:.1%}')
    sensitivity['operating_reserve_usd_m'] = sensitivity['operating_reserve_usd_m'].map(lambda x: f'USD {x:,.0f} million')
    sensitivity.columns = ['Scenario', 'Value / share', 'Enterprise value', 'WACC', 'Terminal growth', 'Terminal ROIC', 'Operating reserve']
    st.dataframe(sensitivity, hide_index=True, width='stretch')
    st.download_button('Download valuation sensitivities (CSV)', (ROOT / 'outputs/phase-3-sensitivities.csv').read_bytes(), file_name='valuation-sensitivities.csv', mime='text/csv')

with ai:
    st.subheader('Manual AI evidence and review')
    st.write('I compared Purdue GenAI Studio and Claude using the same Apple filing excerpt. Both identified a historical product-margin decline; I challenged the assumption that low uncertainty about that fact establishes a future forecast. My approved stress is a modeling judgment.')
    st.code(SOURCE)
    st.caption('Source: Apple FY2025 Form 10-K, p.24. The filing identifies mix and tariff costs, partly offset by favorable costs; it does not establish future magnitude or persistence.')
    st.caption('Paste a single JSON object. Preserve the original response separately; Claude’s raw response requires a labeled extraction because it contains introductory commentary.')
    st.subheader('New interactive scenario')
    st.caption('Loading a saved response does not verify its interpretation or approve the replacement assumptions.')
    st.button('Load saved Gemma response', on_click=load_evidence, args=('data/raw/ai-purdue-gemma-response.txt',))
    st.button('Load validated Claude JSON', on_click=load_evidence, args=('data/processed/ai-claude-extracted.json',))
    st.text_area('Paste or edit extracted AI JSON for source APPLE10K-P24', key='raw_ai')
    st.checkbox('I checked the filing passage and the historical-versus-forecast limitation.', key='verified')
    st.checkbox('I independently approve the five replacement downside margins below.', key='approved')
    st.write('Existing downside margins (%): ' + ', '.join(f'{x*100:.1f}' for x in DOWNSIDE['products_gross_margin']))
    st.caption('Replacement margins are applied once, not added to existing pressure. Reset restores the previously approved path and clears review selections.')
    values = [st.number_input(f'FY{2026+i} product gross margin (%)', min_value=0.0, max_value=100.0,
                              value=v, step=0.1, key=f'margin_{i}') / 100 for i, v in enumerate(APPROVED)]
    current_inputs = (st.session_state['raw_ai'], st.session_state['verified'], st.session_state['approved'], tuple(values))
    if st.session_state.get('review_inputs') != current_inputs:
        st.session_state.pop('review_result', None)
    if st.button('Validate review and compare scenarios'):
        try:
            st.session_state['review_result'] = compare(st.session_state['raw_ai'], 'APPLE10K-P24', SOURCE,
                                                        st.session_state['approved'], st.session_state['verified'], values)
            st.session_state['review_inputs'] = current_inputs
        except (ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
            st.session_state.pop('review_result', None)
            st.error('STOP: evidence or approval is incomplete or invalid. ' + stop_detail(exc))
    if 'review_result' in st.session_state:
        result = st.session_state['review_result']
        st.warning(result['status'])
        left, right = st.columns(2)
        st.subheader('New interactive scenario — not the approved historical case')
        left.metric('Existing downside value per share', f"USD {result['before_downside']:.2f}")
        right.metric('Interactive downside value per share', f"USD {result['after_downside']:.2f}", f"{result['change']:.2f} USD")
        for label, key in [('Before', 'before_risk'), ('After', 'after_risk')]:
            item = result[key]
            st.write(f"{label}: loss USD {item['existing_loss_dollars']:,.2f}; risk cap {item['risk_cap']:.3%}; hypothetical reduction USD {item['reduction_dollars']:,.2f}; valuation {item['gate']}; risk {item['risk_status']}; evidence {item['evidence']}; additional-purchase eligibility {item['purchase_eligibility']}.")
        st.download_button('Download this reviewed comparison (JSON)', json.dumps(result, indent=2), file_name='reviewed-comparison.json', mime='application/json')

with sources:
    st.subheader('Sources and information cutoff')
    st.write('Proposed cutoff: November 3, 2025, 11:59 PM Eastern. The November 3 close is a reference, not an executable fill; any execution is no earlier than the next trading session.')
    st.markdown('- [Apple FY2025 10-K, filed October 31, 2025](https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/aapl-20250927.htm)\n- [Treasury daily par yields](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202511&type=daily_treasury_yield_curve)\n- [Damodaran January 2025 implied ERP](https://aswathdamodaran.blogspot.com/2025/01/data-update-2-for-2025-party-continued.html)\n- [Later SEC-filed corroboration of the historical AAPL close](https://www.sec.gov/Archives/edgar/data/895421/000183988225064062/ms11716_424b2-36919.htm)')
    st.write('Sources were reviewed in December 2026. The Treasury rate’s original posting time and independent contemporaneous price evidence remain unverified; the January ERP is an older model estimate, not a November observation.')
    st.write('The downside is not a probability, VaR estimate, guaranteed maximum loss, or five-year price target. Taxes and trading costs are excluded; the cash sleeve has a zero scenario return. Source licensing and a complete clean-run review remain open.')
