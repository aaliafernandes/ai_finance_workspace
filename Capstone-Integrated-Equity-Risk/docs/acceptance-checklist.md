# Capstone acceptance checklist — evidence and remaining work

These are project-specific acceptance targets, not a substitute for the official rubric descriptors or Brightspace instructions. A 380+/400 score is aspirational, never guaranteed.

## Problem definition and usefulness — 60
- [ ] Explain committee, historical decision, mandate, five-year horizon and distinct repricing scenario.
- [ ] Show material corporate-to-investment data flow, action and student-owned system disposition with conditions and reversal triggers.

## Data integrity and traceability — 60
- [x] Record the historical cutoff and preserve a limited source observation extract, data dictionary and manifest with retrieval dates and caveats.
- [x] Seventy FY2025 statement rows were checked against a separate AI-assisted 10-K transcription; the user subsequently confirmed selected material figures and calculations in `validation/personal-verification-record.md`. Historical market-data timing remains open.
- [ ] Preserve eligible source records, publication/retrieval dates, locators, units, transformations and cutoff.
- [ ] Block inconsistent dates or price bases; distinguish assumptions, historical facts and hypothetical results.
- [ ] For each material input record source observation or labeled judgment, as-of and availability dates, units, definition, transformations and reproducible lineage; review licensing and methodology. Block missing required evidence.

## Financial soundness and judgment — 80
- [x] Document bridge, debt, lease, share, WACC and terminal-value conventions and proposed assumption sensitivity bounds; provide parameterized valuation functions.
- [ ] Review FCFF, WACC, bridge, dilution, terminal sensitivity, scenario and sizing against independent calculations.
- [x] Separately implemented Decimal reconstruction matches all five base and downside FCFF values and terminal NOPAT from historical CSV and approved assumptions. The user verified selected calculations; finance-lease accounting remains a disclosed limitation; see `phase-7b-reconciliation.md`.
- [ ] Explain margin-of-safety gate, existing position, risk limit and required reduction; disclose simplifications and limitations.
- [ ] Derive allocation and reduction quantitatively from results and mandate; identify binding limits and distinguish user-selected policy thresholds from computed outputs.

## Technical execution and usability — 60
- [ ] A stranger starts and operates the Python web app from README in a clean environment.
- [x] AppTest exercised the application review, failure, shared-price contradiction and reset flows; see `validation/phase-5-app-checks.md`.
- [x] User reported all four tabs, review gates, shared-price failure, reset and reviewed-comparison JSON download working in the second manual browser test. Other downloads remain unverified.
- [ ] Complete the remaining independent cold-user checks. A same-machine local-clone run with Python 3.13.17 passed installation, `pip check`, automated checks and a user-reported launch with two tabs inspected; 3.13.15, the other clean-clone tabs and downloads, and remote/separate-machine reproduction remain unverified. See `../validation/clean-run-preparation.md`.
- [ ] Guarded load-bearing generative AI, student review, failure behavior, manual fallback and credential-safe configuration work and are documented.
- [x] Generate visible executed output with inputs, date and financial results: `../outputs/committee-executed-results.md`. Commit and confirm access in the final submission remain open.
- [x] Test a simultaneous known mandate breach and unrelated missing evidence: FAIL and UNVERIFIED remain separate; see `../validation/phase-2-status-and-visible-output.md`.

## Validation, sensitivity and reproducibility — 100
- [x] Synthetic hand-calculated FCFF, WACC, one-year DCF/bridge and invalid-input checks passed; see `validation/phase-2-checks.md`.
- [ ] Independent arithmetic, known-answer and boundary checks cover valuation, sizing, breach and reductions.
- [x] Phase 3 conditional arithmetic was independently recalculated using Decimal without importing production finance code; see `validation/independent_check.py`. Full independent forecast/evidence and terminal economics checks remain open.
- [x] Approved 15% terminal ROIC is implemented with 10% and 20% sensitivity; normalized terminal arithmetic is independently checked. Immediate transition and scenario evidence remain subject to review.
- [ ] Test WACC, growth, bridge and downside sensitivity; demonstrate cross-component contradiction or shared-input failure and STOP behavior.
- [ ] Preserve a documented challenged/corrected AI output and substantive evidence check.
- [ ] Complete student's independently authored AI-off prediction and pre-run commit, AI-closed experiment, outputs, reconciliation, decision effect and diagnosis.
- [x] Prediction preserved in pre-run commit; user reported an AI-closed run. Downloaded JSON was preserved and checked against the saved approved baseline and prediction, including full-precision reconciliation. Separate AI-assisted analysis and the application snapshot timing limitation are recorded in `validation/locked-changed-input-post-experiment.md`; original runtime state and AI-off status are not independently established by the artifact.
- [x] Record the partial same-machine clean-run procedure, actual outcome and dependency and reproducibility limitations; remaining cold-user checks are above.
- [ ] Preserve actual material AI prompts and outputs, verification, corrections and the user's authentic reflection; compare two independent AI systems on the same task and evidence and document disagreements, verification and the user's judgment.
- [x] Preserve the shared prompt and two actual user-supplied AI outputs; validate quotations/schema and record the user's substantive uncertainty qualification. See `ai-comparison-record.md`.
- [x] User supplied verbatim reflections and approved a single replacement downside margin path; actual before/after results and conditional independent formula verification are saved. The consolidated AI-use record links the evidence; remaining historical-source timing and final submission review remain open.
- [ ] Diagnose any locked-prediction discrepancy through the financial mechanism and formula, not merely its direction; explain unchanged decisions as applicable.
- [ ] Do not claim out-of-sample predictive performance without evidence or tune assumptions solely to a preferred result; document revisions and reasons.

## Professional communication — 40
- [ ] Required opening statements in README, memo, each video and launch draft; student owns decisions.
- [ ] Complete consistent memo, validation record, ~800-word launch draft, accessible videos and corrected transcripts; check titles, durations and timestamp index.
- [ ] Verify exact current Brightspace manifest rows, repository and video access, attachments, receipt and deadline. No Edition A/B submission.
- [ ] Use accurate first-person ownership in final wording, with truthful AI attribution and only checks actually performed; have the user review personal assertions.
- [x] Seven personal checks were individually confirmed; Check 7's original explanation and prior AI guidance are disclosed in `../validation/personal-verification-record.md`. The remaining source and clean-environment uncertainties are separate.
- [ ] Confirm final uploaded recordings against transcripts without adding unspoken statements; record actual video titles, durations, indices and access checks.
- [ ] Audit README, mandate, app, memo, validation, launch post, videos, transcripts and manifest for consistent values, disclosures and statuses; resolve a discrepancy ledger.
- [ ] Remove obsolete task notes, placeholders and contradictory completion claims from final deliverables while retaining clearly labeled legitimate history.
- [ ] Keep Video 1 focused on research/AI checks, Video 2 on technical ownership and validation, and Video 3 on the committee decision and live system.

Detailed feedback-to-evidence mapping: `project-2-feedback-corrective-actions.md`. The approved financial assumptions have been implemented; remaining evidence and corrective-action items are tracked there. The independent prediction and reported experiment are recorded in `../validation/locked-changed-input-post-experiment.md`.

**Current status:** The pre-run prediction and user-reported AI-closed experiment exist; the downloaded JSON has been preserved and reconciled. The application snapshot postdates the reported run, and final evidence/communication tasks remain open. See `final-source-financial-audit.md` and `../validation/locked-changed-input-post-experiment.md`.

Capstone videos: 6, 10 and 8 minute maximums; Video 3 opens with a live system demonstration. Written parts are Markdown in `docs/` and the same files are attached in Brightspace. The course architecture says 14 manifest rows including launch draft and AI file/function pointer; exact template and any ranked tiers remain to be verified in Brightspace. Sources checked December 9, 2026: https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md and https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/major-project-student-checklist.md .
