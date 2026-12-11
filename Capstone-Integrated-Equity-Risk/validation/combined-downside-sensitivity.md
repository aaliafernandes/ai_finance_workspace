# Combined downside sensitivity — December 10, 2026

This is an additional user-approved sensitivity, separate from the approved baseline and the locked changed-input experiment. The user approved the reviewed downside operating path, 10% WACC, 10% terminal incremental ROIC and unchanged 2.5% terminal growth before calculation. It is a hypothetical scenario, not a forecast, probability or revision of the approved assumptions. The [script](../src/run_combined_sensitivity.py) produces [full-precision output](../outputs/combined-downside-sensitivity.json) without running the locked case.

| Measure | Approved reviewed downside baseline | Combined stress | Change |
| --- | ---: | ---: | ---: |
| WACC / terminal ROIC / terminal growth | 9.1928% / 15% / 2.5% | 10% / 10% / 2.5% | WACC +0.8072 percentage points; ROIC −5 points |
| Downside value per share | USD 89.27 | USD 74.75 | −USD 14.52 |
| Existing USD 200,000 position scenario loss | USD 133,643.24 | USD 144,434.73 | +USD 10,791.49 |
| Risk-permitted allocation | 0.748% | 0.692% | −0.056 percentage points |
| Reduction to restore modeled risk compliance | USD 125,173.92 | USD 130,764.57 | +USD 5,590.66 |
| Remaining hypothetical holding | USD 74,826.08 | USD 69,235.43 | −USD 5,590.66 |
| Valuation gate / risk / evidence | FAIL / FAIL / UNVERIFIED | FAIL / FAIL / UNVERIFIED | No change in statuses |

The downside operating path, including the previously approved margin stress, is unchanged and applied once. A higher discount rate reduces the present value of the future cash flows. A lower terminal ROIC requires a higher terminal reinvestment fraction for the same 2.5% growth: 2.5% / 15% = 16.67% in the baseline versus 2.5% / 10% = 25% in the combined case. This leaves less terminal cash flow available and further reduces value. Both assumptions are scenario judgments, not independent historical observations.

The $116.41 base-case valuation used for the purchase gate is held fixed in this stress; the exercise specifically changes the reviewed downside valuation and downstream risk, not the approved base-case decision inputs. Thus the gate FAIL is inherited from the unchanged base value, not a revalued base under 10% WACC and 10% ROIC. The immediate-loss formula uses the same $269.05 reference and $200,000 existing holding. Lower downside value increases loss and reduces the weight permitted by the fixed $50,000 loss budget. Purchases remain blocked; this sensitivity would require a larger conditional reduction if the committee chose to apply this scenario. It does not change the user's approved baseline recommendation or authorize a trade.

The script independently recalculates the stressed terminal FCFF, DCF, equity bridge and portfolio risk using Decimal and compares them with the engine to within USD 0.0000001 (or the same fractional tolerance for weight). That is an independent formula check using the engine's forecast rows and common assumptions, not independent source validation or an independent forecast. The case demonstrates the decision effect of one joint stress, not a worst case, confidence interval, probability, predictive backtest or exhaustive combined sensitivity. Finance-lease accounting, the immediate terminal transition, cash-return and source-timing limitations remain.
