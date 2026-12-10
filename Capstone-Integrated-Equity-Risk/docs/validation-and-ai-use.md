# Validation and AI use — working record

**AI use:** I used OpenAI Codex for development and subsequent analysis, and Purdue GenAI Studio and Claude for the evidence comparison documented in [the comparison record](ai-comparison-record.md).

**Ownership and educational purpose:** I own the analysis and decisions. This project is educational and is not investment advice.

## Locked changed-input record

My independently authored prediction is preserved unchanged in [the prediction file](../validation/locked-changed-input-prediction.md), committed as `c203cb53b5f7160c8300f006b3b44bd80f55d8a6` at 9:14:35 AM EST on December 10, 2026. I reported executing the experiment with AI closed at approximately 9:18 AM. [The separate post-experiment record](../validation/locked-changed-input-post-experiment.md) distinguishes my reported results from subsequent Codex-assisted analysis and records the application snapshot timing limitation.

The original downloaded changed-case JSON is preserved in [validation](../validation/locked-experiment-result.json) and is byte-identical to the original workspace download. Its changed path and full-precision results were checked against the separately saved approved baseline; its own `before_downside` is the older USD 90.33 comparison, not my locked baseline. See the post-experiment record for the exact reconciliation and AI-assisted diagnosis.

**Pending:** my own post-run diagnosis where required, source timing, isolated clean run, and final consistency and submission review. The application snapshot was committed after the reported run; it cannot prove the exact earlier code state. The artifact does not itself contain a run timestamp or code hash.

## Other validation and AI records

See [AI comparison](ai-comparison-record.md), [Phase 3 checks](../validation/phase-3-checks.md), [manual AI checks](../validation/manual-ai-checks.md), and [application checks](../validation/phase-5-app-checks.md). These are working records; final accuracy, source and submission checks remain incomplete.

Phase 7A source and financial reconciliation is in [the integrity review](phase-7a-integrity-review.md). On December 10, 2026, 70 copied FY2025 statement rows matched a separate AI-assisted transcription of the 10-K. The full 16-test suite, Decimal DCF/risk checks, reviewed-scenario arithmetic and saved-artifact checks passed in the existing workspace interpreter. `pip check` reported no broken requirements there. This is not an independent human audit, a new experiment run or a clean isolated installation. Exact Treasury publication time, contemporaneous price provenance, mixed lease accounting and terminal transition remain limitations.

Phase 7B adds [independent forecast reconstruction, the finance-lease diagnostic and the AI-to-risk pathway](phase-7b-reconciliation.md). Five base and five original downside FCFF values and terminal NOPAT matched separate Decimal calculations from historical data and assumptions. A finance-lease debt/WACC-only sensitivity is explicitly incomplete; no financial assumption or output was changed. Suggested personal verification checks are pending my actual completion.

I selected retention of the existing valuations with an explicit finance-lease accounting limitation. The partial debt/WACC sensitivity is not a complete correction and does not change my approved financial output. My personal source and calculation checks are pending until I complete and confirm them.
