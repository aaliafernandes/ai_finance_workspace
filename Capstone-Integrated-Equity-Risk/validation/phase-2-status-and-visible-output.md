# Pre-recording Phase 2 — status semantics and visible output

December 10, 2026. This record concerns the approved historical scenario; the locked changed-input experiment was not rerun.

## Status contract

`src/integrated.py::portfolio` reports valuation eligibility (`gate`), portfolio `risk_status`, and `evidence` separately. `purchase_eligibility` is `BLOCKED` if valuation or risk fails, `UNVERIFIED` when those pass but evidence is not attested, `NO_CAPACITY` when all three pass but no risk/concentration capacity remains, and `ELIGIBLE` only when all pass and capacity is positive. `additional_dollars` is zero unless eligible. Missing evidence defaults to unverified; an evidence argument must be boolean.

A committee may consider a conditional decision to freeze or reduce even when gates fail or evidence is incomplete. `committee_decision_readiness` is `CONDITIONAL` when evidence is unverified, or `EVIDENCE_DECLARED` when the caller attests it is sufficient. The legacy boolean `decision_ready` mirrors that caller attestation; neither field independently verifies evidence, grants system approval or authorizes a purchase. A contradictory shared reference price raises STOP before any statuses/results are issued. Current app and manual workflow pass `evidence=False`; review checkboxes do not silently resolve separate historical source uncertainty.

The approved historical JSON downloaded by the app includes current rule statuses and separately labeled preserved original comparison. Interactive JSON uses current workflow statuses. The preserved pre-change artifacts retain their historical fields and are not overwritten.

## Visible executed output

The intended manifest artifact is [`outputs/committee-executed-results.md`](../outputs/committee-executed-results.md). `src/generate_visible_results.py` actually recalculates the base, original downside and approved reviewed downside with the financial engine, calculates risk, checks those results against preserved baseline files, and writes the report. Assumption descriptions and the approved committee judgment are identified as documented human inputs, not model-generated recommendations. It does not run the locked experiment. The report provides the historical cutoff, reference price, mandate, principal assumptions, calculated results, separate rule statuses, user's approved recommendation, provenance and limitations without requiring code execution.

## Validation actually performed

Using the Python 3.13.17 virtual environment from the same-machine clean clone, against the working project, the report generator succeeded and the full unittest suite passed **18 tests** on December 10. Targeted tests cover gate FAIL/risk PASS/evidence PASS; gate PASS/risk FAIL/evidence PASS; gate PASS/risk PASS/evidence UNVERIFIED; all three PASS with capacity; risk FAIL plus UNVERIFIED evidence; a zero-capacity boundary; shared-price contradiction; and the actual approved baseline. AppTest also checks the displayed blocked purchase and conditional committee assessment. Streamlit reported bare-mode context warnings; tests passed.

The six validation scripts `verify_fy2025_transcription.py`, `independent_forecast_reconstruction.py`, `independent_check.py`, `check_ai_reviewed.py`, `validate_ai_comparison.py` and `verify_locked_artifact.py` all returned exit code 0. Their stated limitations apply: shared inputs, AI-assisted transcriptions and arithmetic checks are not independent proof of forecasts or source publication timing. Artifact validation reads preserved results and does not execute the locked case. The original downloaded and preserved artifact matched SHA-256 `9e3cb7325b2cbe2f6fd0f99ac985c264b30a2544d0ee6e33f15be512cfa51634`.

Baseline recalculation matched USD 116.41 base, USD 90.33 original downside, USD 89.27 reviewed downside, USD 269.05 reference, −131.12% margin of safety, USD 133,643.24 scenario loss, 0.748% risk-permitted allocation and USD 125,173.92 conditional reduction, at displayed precision. Finance-lease treatment, terminal assumptions, source timing, unpinned transitive dependencies and incomplete independent clean-user checks remain limitations. The updated downloads still need fresh manual browser verification; the earlier clean clone predates these changes. The capstone snapshot was subsequently committed and pushed as `f099686acaff30345cdcd22aabf88b9d1f7e2298`; logged-out and instructional-team access remain unverified.

## Updated application — Committee Overview manual check

On December 10, 2026, the user personally opened the updated application and reported that all five expected statuses—valuation FAIL, risk FAIL, evidence UNVERIFIED, additional purchases BLOCKED and committee assessment CONDITIONAL—displayed correctly. The user also confirmed the approved financial figures, first-person AI disclosure, charts and committee recommendation were displayed correctly. The Committee Overview check passed based on the user's report. This confirmation does not establish that other tabs, downloads, or repository access were checked in this session.
