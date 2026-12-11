"""Generate a human-readable approved-scenario report; never runs the locked case."""
import json
from datetime import datetime, timezone
from pathlib import Path

from integrated import ASSETS, DEBT, DOWNSIDE, GROWTH, PRICE, RESERVE, SHARES, TAX, calculate, portfolio

ROOT = Path(__file__).resolve().parents[1]
saved_base = json.loads((ROOT / 'outputs/phase-3-results.json').read_text(encoding='utf-8'))
saved_review = json.loads((ROOT / 'outputs/ai-reviewed-comparison.json').read_text(encoding='utf-8'))
review_path = [.345, .343, .34, .34, .335]  # previously approved path, not the locked changed case
if saved_review['reviewed_margin'] != review_path:
    raise ValueError('Saved approved margin path differs; do not publish results')
base = calculate()
original = calculate(DOWNSIDE)
reviewed = calculate(dict(DOWNSIDE, products_gross_margin=review_path))
risk = portfolio(base['per_share'], reviewed['per_share'], evidence=False)
for actual, expected in ((base['per_share'], saved_base['base']['per_share']),
                         (original['per_share'], saved_base['downside']['per_share']),
                         (reviewed['per_share'], saved_review['after_downside']),
                         (risk['existing_loss_dollars'], saved_review['after_risk']['existing_loss_dollars']),
                         (risk['reduction_dollars'], saved_review['after_risk']['reduction_dollars'])):
    if abs(actual - expected) > 1e-7:
        raise ValueError('Calculated values differ from preserved approved outputs; do not publish')

timestamp = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
report = f'''# Integrated Equity Valuation and Portfolio Risk Decision System — executed results

Generated {timestamp} by `python -B src/generate_visible_results.py` from the current financial engine. The results table is calculated by the model and checked against preserved outputs; descriptions of assumptions and the user's approved judgment are documented inputs, not model-generated claims. Educational analysis, not investment advice. This report is the approved baseline scenario, not the locked changed-input experiment.

## Decision context and inputs

- Historical information cutoff: November 3, 2025, 11:59 p.m. Eastern. The observed reference close is **USD {PRICE:.2f}/share**, not an executable fill; execution is no earlier than the next trading session. Exact Treasury publication time and contemporaneous price availability remain unverified.
- Hypothetical portfolio: USD 10,000,000; existing Apple holding USD 200,000 (2%); 98% cash; five-year horizon. The separate downside scenario is an immediate repricing with a 0% cash return.
- Mandate: maximum Apple allocation 5%; minimum base margin of safety 15%; portfolio downside-loss budget 0.5% (USD 50,000).
- DCF inputs: 10-year Treasury proxy 4.13%; January 2025 estimated ERP 4.33%; beta 1.20; pretax debt-cost proxy 4.50%; normalized tax {TAX:.0%}; terminal growth {GROWTH:.1%}; terminal incremental ROIC 15%; incremental dilution 1%. Operating liquidity reserve is 8% of FY2025 revenue, USD {RESERVE:,.2f} million. Financial assets are USD {ASSETS:,.0f} million, debt USD {DEBT:,.0f} million, and period-end shares {SHARES:,.3f} million before dilution.
- Reviewed downside product gross-margin path FY2026–FY2030: {', '.join(f'{x:.1%}' for x in review_path)}. The 0.5 percentage-point stress is an approved modeling judgment, not a quantified future forecast from the filing. Full forecasts and source lineage: [methodology](../docs/phase-3-methodology.md), [source manifest](../docs/source-manifest.md), [AI comparison](../docs/ai-comparison-record.md).

## Executed model results

| Measure | Calculated result |
| --- | ---: |
| Base DCF value | USD {base['per_share']:.2f}/share |
| Original downside DCF, before AI-reviewed stress | USD {original['per_share']:.2f}/share |
| Approved AI-reviewed downside DCF | USD {reviewed['per_share']:.2f}/share |
| Base margin of safety, 1 − reference price / base value | {risk['margin_of_safety']:.2%} |
| Existing-position scenario loss | USD {risk['existing_loss_dollars']:,.2f} |
| Maximum risk-permitted Apple allocation, also subject to 5% cap | {risk['max_weight']:.3%} of portfolio |
| Permissible additional purchase | USD {risk['additional_dollars']:,.2f} |
| Hypothetical reduction to scenario-risk limit | USD {risk['reduction_dollars']:,.2f} |
| Remaining holding after that reduction | USD {200000-risk['reduction_dollars']:,.2f} |
| Valuation eligibility / scenario risk / evidence | {risk['gate']} / {risk['risk_status']} / {risk['evidence']} |
| Additional-purchase eligibility / committee assessment | {risk['purchase_eligibility']} / {risk['committee_decision_readiness']} |

The loss is USD 200,000 × max(0, (reference price − reviewed downside) / reference price); the risk-permitted weight is the smaller of 5% and 0.5% divided by the loss fraction. Known rule failures remain failures when evidence is unverified. A conditional assessment is possible; it is not unconditional approval or permission to purchase.

## User-approved committee judgment — not generated by the model

Freeze additional Apple purchases and conditionally reduce the hypothetical holding by the calculated amount. Defer execution until material evidence limitations are addressed and the committee approves the action. **REVISE** the system before approving it for decision use. Reconsider purchases only if both valuation and risk constraints pass using supportable, verified inputs; reassess the reduction if the risk-permitted allocation changes. See the [approved decision memo](../docs/decision-memo.md).

## Material limitations and provenance

Terminal value accounts for approximately {base['terminal_share']:.1%} of base enterprise value; the immediate transition and terminal assumptions materially affect the estimate. Finance-lease accounting remains incomplete; the partial sensitivity is not a full correction. The scenario is not a probability, VaR estimate, guaranteed maximum loss or five-year target. Trading costs and taxes are excluded. The exact pre-run application snapshot for the separate locked experiment was not committed before that run.

The generator checks its calculations against the previously saved [base results](phase-3-results.json) and [AI-reviewed results](ai-reviewed-comparison.json), then writes this report; the saved historical files are not overwritten. Independent and personal check scopes are documented in [validation and AI use](../docs/validation-and-ai-use.md). The locked experiment is not rerun by this generator.
'''
target = ROOT / 'outputs/committee-executed-results.md'
target.write_text(report, encoding='utf-8')
print(f'Generated {target.relative_to(ROOT)}; approved saved baseline checks passed.')
