# Reuse and phased implementation plan

**Historical planning record:** The approved assumptions, financial engine, manual AI comparison and locked experiment have since been completed to the scopes documented in [validation and AI use](validation-and-ai-use.md). The planning language below preserves the original plan; it is not the current status. No validation is inherited merely by reusing earlier work.

| Existing source | Function or component | Planned treatment |
| --- | --- | --- |
| `../Project-1/Project-1-Apple/src/build_proforma.py` | `build_model`, `validate_year` | Adapt reviewed forecast and reconciliation logic; externalize assumptions and preserve independent checks. |
| `../Project-1/Project-1-Apple/src/build_dcf.py` | `calculate_wacc`, `calculate_fcff`, `dcf_value`, `solve_reverse_dcf` | Adapt finance logic and repair bridge, WACC, share, timing and sensitivities; validate independently. |
| `../Project-1/Project-1-Apple/src/build_scenarios.py` | `fcff_rows` and scenario construction | Adapt a coherent downside, not an unexplained multiplier. |
| `../Project-2-Portfolio-Stability/src/portfolio_engine.py` | `validate_weights`, `grid_weights` | Adapt only generic validation/grid patterns; existing code assumes four ETFs. Do not reuse minimum-volatility result as the new decision. |
| `../Project-2-Portfolio-Stability/src/mandate_verdicts.py` | `RuleVerdict`, `assess` | Adapt status model; replace hard-coded Meridian ETF rules with the student-selected mandate. |
| `../Project-2-Portfolio-Stability/src/stress_tests.py` | `validate_stress_case`, `run_stress_case` | Adapt validation and result patterns; create and independently verify a distinct DCF repricing scenario. |
| `../Project-2-Portfolio-Stability/src/data_pipeline.py` | `validate_and_align` | Borrow provenance and rejection principles only; no automatic use of post-cutoff data. |
| `../Project-2-Portfolio-Stability/app/streamlit_app.py` | Streamlit shell | Adapt layout and error-handling patterns, then conduct a fresh cold run. |
| `../Labs/Lab-16-Provenance-Gate/asof.py` | `as_of_filter` | Adapt point-in-time checks if appropriate; publication availability must be demonstrated. |
| `../Labs/Lab-19/app.py` | `unprinted_numbers` | Inspiration for numeric checks only; matching numbers does not establish evidence support. |

## Remaining phase gates — all pending

The financial assumptions require the user's approval before Phase 3 starts. Apply every relevant action and acceptance test in `project-2-feedback-corrective-actions.md` throughout the remaining phases; no item there is complete merely because it is planned.

1. **Phase 3, after assumption approval:** complete valuation and risk-sizing implementation with traceable observations, source-methodology and licensing review, explicit assumptions, independent calculations, coherent sensitivities, derived limits and rule-level FAIL/UNVERIFIED tests. Preserve changes and reasons without tuning to a preferred action. Keep the zero cash return and immediate repricing distinct from the five-year horizon.
2. **Phase 4:** resolve the Purdue API environment-access issue, integrate guarded evidence review and maintain actual material AI interactions. Run a genuine same-task, same-evidence comparison using two independent AI systems, preserve both outputs, verify disagreements, and obtain the user's own final judgment and reflection. If unavailable, report it pending; do not substitute invented evidence.
3. **Validation and locked record:** conduct static-model independent arithmetic, boundary and cross-component checks. The user independently authors the AI-off locked prediction and commits it before the AI-closed run; preserve actuals, decision effect and a substantive formula-based financial diagnosis. Do not infer or backfill prediction or claim unsupported out-of-sample predictive performance.
4. **Communication and submission:** use accurate first-person ownership in final surfaces without attributing unperformed work; complete memo, validation record, launch draft, app and visible output. Give each video its distinct research/AI, technical, or committee purpose. Check final uploads against corrected verbatim transcripts, complete each current manifest row with actual titles/durations/timestamps and verified access, and audit consistency across all surfaces. Resolve stale task notes and contradictory statuses while retaining clearly dated history. Submit early and verify receipt.

Timing is contingent on access, student checkpoints and source quality. Protect validation and submission time; omit optional historical optimization or advanced portfolio models.
