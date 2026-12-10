# Locked changed-input record — preparation only

**Not executed. No prediction has been written or selected here.** The course requires a human-authored prediction without AI assistance, committed before the run, and an AI-closed experiment. The final record belongs in `docs/validation-and-ai-use.md`. See the [course architecture](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/PROJECT-SUBMISSION-ARCHITECTURE.md) and [student checklist](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/major-project-student-checklist.md).

## Suitable choices to consider — choose independently

- **One product gross-margin input in a single forecast year** in the app's reviewed downside path. It feeds operating income, cash flow, downside value and the scenario-loss check. It is editable in the app, but the chosen new value must be different from scenarios already seen; select an exact original and new value without requesting AI input.
- **Terminal ROIC or operating-liquidity reserve** are material valuation drivers, but are not currently editable in the interface. They require a verified, user-operated parameter path before they can be used; the existing sensitivity rows have already been generated and must not be presented as an unseen locked run.

Do not reuse the already executed 0.5-percentage-point five-year AI-reviewed sensitivity or the saved sensitivity-table cases as a prospective unseen experiment. Review the saved outputs before choosing a test if needed, but do not run the selected new case before the prediction is committed. Choose an input, old/new values, output metric and decision effect yourself; no suggestion here supplies a prediction or result.

## Procedure

1. Choose one material input and a new value; specify units, baseline and the exact output and decision-rule effect you intend to observe. Freeze the relevant code, inputs, baseline output and as-of date. Avoid selecting an already-run case. Close AI tools, coding assistants and AI-powered autocomplete before composing your prediction.
2. On your own, write and timestamp the prediction, including input name and old/new values with units, expected numerical result or magnitude and direction, expected decision effect, and financial reasoning. Do not ask AI to write, revise, format or choose the prediction. Record uncertainty honestly.
3. Commit the unchanged prediction to GitHub before the run; retain its commit ID, timestamp and file location. Verify the commit includes only intended files and no credentials. A later reconstruction does not replace a pre-run commit. Follow any stricter course or Brightspace instructions.
4. With AI closed, execute the changed-input case once as specified. Preserve baseline and changed outputs, input values, model version, run timestamp and any error. Do not adjust other assumptions or silently rerun after seeing the result.
5. Personally reconcile the prediction and actual result, including output direction and units, decision effect, and a substantive financial and mathematical explanation tied to the actual formula and binding constraints. If the action does not change, explain why; if the test fails, preserve the failure and diagnose it rather than concealing it.
6. After completing the AI-closed work, incorporate the unchanged prediction and actual evidence into `docs/validation-and-ai-use.md`, with appropriate AI-use disclosure and links to the pre-run commit and outputs. Keep the written record, app, memo and video demonstration consistent.

This guide is preparation and does not attest that the prediction or run occurred. Actual command and input instructions depend on the independently chosen test and should be settled before the AI-off checkpoint; do not expose a private prediction to AI before the run.
