# Phase 2 valuation repair record

The new standalone calculation module is an analytical building block, not a finished capstone app or a validated Apple recommendation. Its input contract is parameterized and refuses invalid inputs. It does not import or modify Project 1. The design follows Project 1's FCFF/DCF structure (`src/build_dcf.py`, `src/build_scenarios.py`) with the following repairs:

1. **Bridge:** EV plus financial assets less an explicit required operating reserve and debt; reserve must be supplied and may not exceed financial assets. A reserve is an analytical assumption, not a verified cash restriction. Do not deduct it again through operating working capital. Report other omitted non-operating claims if material.
2. **Debt and leases:** book commercial paper plus term debt is a proxy for market debt in the bridge and WACC weights. Lease liabilities remain in operating costs; exclude from financial debt in this convention, avoiding double counting. A lease-capitalized variant requires corresponding operating/EV adjustments, not just an extra subtraction.
3. **Shares and SBC:** use period-end issued shares plus explicitly justified incremental dilutive claims, not FY2025 weighted-average diluted EPS shares or an unlinked forecast buyback decline. FCFF retains share-based compensation as an expense; do not add it back while also charging dilution without a reconciled convention. Future repurchases cannot be counted twice through both projected cash flows and a reduced share denominator. Dilution remains a review judgment.
4. **WACC:** calculated from a parameterized CAPM, after-tax cost of debt and positive market equity and debt inputs. Existing beta 1.20 and debt cost 3.50% remain unsourced assumptions, not verified market yields; debt uses book proxy. ERP is the January estimate, not a November observation.
5. **Terminal sensitivity:** parameterized Gordon terminal value requires WACC > g and reports PV terminal share. A grid must expose both WACC and g and flag near-boundary instability. Finite-horizon year-end discounting is retained; valuation date is shortly after FY2025 year-end, so stub-period approximation is disclosed and materiality should be checked.
6. **Scenario consistency:** compute each year's FCFF from EBIT, normalized operating tax, D&A, positive capex and change in operating NWC. Rebuild downside through coherent operating drivers and verify articulation; do not demand a downside below market or encode an action. Project 1's scenario script contains a below-market assertion and preset actions; neither is adopted.

## Ranges proposed for student review, not measured confidence intervals

| Driver | Proposed test range | Rationale and unresolved judgment |
| --- | --- | --- |
| Beta | 1.0–1.4 | Brackets Project 1's assumed 1.20; illustrative market-risk sensitivity, not a measured beta interval. |
| ERP | 3.5%–5.5% | Brackets January 4.33% model estimate and its time mismatch; not a documented November confidence interval. |
| Pretax debt cost | 3.5%–5.5% | Stresses upward from the original assumed 3.5%; not an observed Apple bond-YTM range or a symmetric confidence interval. |
| Terminal growth | 1.5%–3.0% | Conservative nominal perpetual-growth sensitivity around original 2.75%; only valid below WACC. |
| Operating liquidity reserve | 0%–100% of FY2025 reported cash equivalents, with all marketable securities separately reviewed | Bounding convention, not proof of actual cash need or that securities are unrestricted. Wider exclusions may be necessary. |
| Normalized tax | 14%–18% | Brackets reported 15.6% and prior 15% assumption; actual forward tax depends on jurisdiction and tax law. |
| Downside drivers | Review lower product/services growth, margins and higher reinvestment versus base together | No numerical downside case approved; compare with historical levels and cutoff-eligible evidence, avoid arbitrary stacking or conditioning on desired decision. |
| Dilution | Current outstanding shares plus 0–2% illustrative incremental claims | Sensitivity only, not an estimate of awards; independently reconcile awards before selecting a base. |

Ranges are proposed analytical stress bounds, not empirically established distributions. Student review is required before use as decision assumptions. Confirm economic plausibility and interaction across cases; a stress is not a locked experiment.
