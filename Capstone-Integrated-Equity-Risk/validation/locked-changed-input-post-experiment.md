# Locked changed-input experiment — post-run record

**Status:** The user reports completing the experiment independently with AI closed on December 10, 2026, at approximately 9:18 AM EST. This record was prepared afterward with OpenAI Codex assistance. The user supplied the downloaded JSON, now preserved as `locked-experiment-result.json`; its exact event timestamp and the code version used are not embedded in the artifact. File verification did not rerun the experiment.

## Pre-run record and reproducibility

The unchanged human-authored prediction is [`locked-changed-input-prediction.md`](locked-changed-input-prediction.md), commit `c203cb53b5f7160c8300f006b3b44bd80f55d8a6`, committed December 10 at 9:14:35 AM EST and pushed before the reported run. It specifies FY2027 product gross margin from 34.3% to 36.0%, with the approved reviewed downside as baseline. The prediction's stated authorship and AI-off status are the user's attestation, not an independent forensic finding.

The app file was not present in that prediction commit and was untracked before the reported 9:18 AM run. Current application and financial code were committed and pushed afterward at **9:25:36 AM EST**, commit `76731734bcec1798fbd69a490021382087d54c73`. This is an honestly dated post-run snapshot; it does not prove the exact code state used for the run. No application code was committed before the experiment in the prediction snapshot. Preserve the user's downloaded run artifact and any screenshots or logs for corroboration. No backdating or claim of immutable pre-run app state is appropriate.

## Artifact verification and user-reported observations

The original was found as `../locked-experiment-result.json.json` and copied without modification to `locked-experiment-result.json`; both have SHA-256 `9e3cb7325b2cbe2f6fd0f99ac985c264b30a2544d0ee6e33f15be512cfa51634`. `verify_locked_artifact.py` parses and checks the preserved bytes and saved input paths without running the model. The artifact's `reviewed_margin` is [34.5%, 36.0%, 34.0%, 34.0%, 33.5%]; the previously saved approved baseline path in `../outputs/ai-reviewed-comparison.json` is [34.5%, 34.3%, 34.0%, 34.0%, 33.5%]. Thus the saved paths differ only in FY2027. This supports the reported inputs but does not establish all runtime state or the time of execution.

**Critical interpretation:** The downloaded JSON's `before_downside` is 90.33016995644157, the original pre-AI downside; its `change` of −0.8240197138850789 compares against that older case. Neither is the locked prediction baseline. The correct baseline is the `after_downside` in the previously saved approved AI-reviewed output: 89.26643107129085. The following display values are rounded as reported:

| Measure | Reviewed baseline | User-reported actual | Reported change | Prediction comparison |
| --- | ---: | ---: | ---: | --- |
| Downside value/share | USD 89.27 | USD 89.51 | +USD 0.24 | Increased; within predicted USD 89.50–91.50 range. |
| Existing-position scenario loss | USD 133,643.24 | USD 133,465.04 | −USD 178.20 | Decreased, as predicted. |
| Maximum permitted allocation | 0.748% | 0.749% | +0.001 percentage points at displayed precision | Increased, as predicted. |
| Hypothetical reduction | USD 125,173.92 | USD 125,074.01 | −USD 99.91 | Not given a separate numeric prediction. |
| Scenario risk compliance | FAIL | FAIL | No change | Reported status remains a breach. |
| Evidence readiness | UNVERIFIED | UNVERIFIED | No change | Reported status remains unverified. |

Full-precision artifact reconciliation against the saved reviewed baseline:

| Measure | Approved baseline | Downloaded actual | Actual minus baseline |
| --- | ---: | ---: | ---: |
| Downside USD/share | 89.26643107129085 | 89.50615024255649 | +0.23971917126564 |
| Scenario loss USD | 133643.24023691443 | 133465.04349187404 | −178.19674504039 |
| Maximum allocation, portfolio fraction | 0.007482608160556884 | 0.007492598614864158 | +0.000009990454307274 |
| Hypothetical reduction USD | 125173.91839443117 | 125074.01385135841 | −99.90454307276 |

The allocation change is +0.0009990454307274 percentage points. The downloaded actual's rounded fields reproduce the user's report. The baseline artifact and changed artifact do not include a complete immutable code version or execution timestamp; independently authored/AI-closed execution remains the user's attestation.

## Subsequent AI-assisted financial and mathematical diagnosis

The input change is **1.7 percentage points**, or 0.017 in the model, not a 1.7% relative change in margin. Given the existing downside forecast's FY2027 product revenue of approximately USD 303,871.569 million (Project 1 saved scenario income statement; product revenue is unchanged by the gross-margin driver), multiplying by 0.017 yields approximately USD 5,165.817 million higher FY2027 gross profit and EBIT before any working-capital effects. At the 15% operating tax assumption, the incremental NOPAT is approximately USD 4,390.944 million. This is a reconstruction from the saved forecast and code, not a verified extraction from the user's downloaded run.

The working-capital channel explains why the valuation increase is smaller than an undiscounted profit comparison might suggest. The model scales both inventory and accounts payable with total cost of sales, using FY2025 ratios of 5,718/220,960 and 69,860/220,960. The lower FY2027 cost reduces both, and the larger payable reduction makes operating NWC increase by approximately USD 1,499.574 million. Consequently, reconstructed FY2027 FCFF rises by about USD 2,891.370 million after tax and working-capital effects. Because the selected change affects only FY2027 and the following year's driver returns to its unchanged path, the NWC effect reverses in FY2028, adding roughly USD 1,499.574 million to FY2028 FCFF relative to baseline. Discounting these two approximated differences at the recorded 9.1928% WACC and dividing by approximately 14,920.993 million diluted shares gives a reconstructed increase of about **USD 0.24 per share**. This diagnostic depends on the post-run snapshot and shared assumptions; it is not a substitute for the missing full-precision run artifact or an independent recreation of the original run.

The actual 89.50615024255649 lies within the user's predicted 89.50–91.50 range, so there is no range miss. The range is not a point prediction; no arbitrary midpoint is attributed to the user. Rounded display differences differ slightly from the full-precision changes above.

The scenario loss formula for the existing USD 200,000 Apple position is `200,000 × (269.05 − downside value) / 269.05`, with cash assumed to have zero scenario return. The user-reported loss is consistent with the higher downside value reducing the hypothetical loss. The maximum risk-permitted weight is `0.005 / loss_fraction`, constrained by the 5% concentration cap. Since reported scenario loss remains well above the USD 50,000 budget, risk compliance is still FAIL, and the permitted allocation remains below the existing 2% weight. The reported hypothetical reduction falls by USD 99.91 but does not disappear. The base valuation and 15% eligibility rule were not changed by the reported downside input, so additional purchases remain frozen under the existing gate. This is a rule-level decision implication, not a claim that a final committee recommendation was made.

## Evidence still required

- The downloaded JSON and baseline have been reconciled and their differing comparison bases are explicitly documented. A JSON artifact alone cannot prove AI was closed or establish the exact pre-run code version.
- Preserve the user's personally authored post-run diagnosis if the course requires it; this analysis is explicitly AI-assisted. Retain screenshots, timestamps and any contemporaneous local code snapshot if available.
- Include this record, the unchanged prediction and evidence pointers in the final `docs/validation-and-ai-use.md`; resolve source timing and clean-environment gaps separately.
