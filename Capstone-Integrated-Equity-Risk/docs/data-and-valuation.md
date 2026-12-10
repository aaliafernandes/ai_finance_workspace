# Data requirements and valuation repair register

Decision cutoff: November 3, 2025 after market close; later retrieval must not introduce later information. Sources and observations require documented publication date, retrieval date, units, locator and transformations. A November 3 close is a reference, not a fill; any execution analysis needs a later, sourced price and timing rule.

| Input | Existing evidence / required work |
| --- | --- |
| Apple FY2025 statements and debt | Project 1 processed history and SEC FY2025 10-K filed October 31, 2025: https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/aapl-20250927.htm . Reconcile relevant values to filing and save locators. |
| AAPL reference close | Project 1 records $269.05 on November 3, 2025; independently corroborated in SEC-filed third-party prospectus https://www.sec.gov/Archives/edgar/data/895421/000183988225064062/ms11716_424b2-36919.htm . Preserve a retrieval record and distinguish unadjusted close from adjusted prices. |
| Treasury 10-year rate | Project 1 records 4.13%; recheck official dated Treasury record and preserve it before use. |
| Equity risk premium | Project 1 records 4.33% January 2025 Damodaran estimate; confirm source and date, disclose timing gap, test range or use better eligible evidence. |
| Beta, pretax debt cost | Existing 1.20 and 3.50% are assumptions, not verified historical market observations. Source an eligible methodology if feasible, otherwise retain assumption labels and test ranges. |
| Cash return, repricing horizon | Student confirmed zero cash scenario return and immediate hypothetical repricing to downside intrinsic value, distinct from the five-year investment horizon. |
| Portfolio and risk limits | Student-selected hypothetical mandate, not sourced market data. |

Do not use Project 2's full 2021–2026 adjusted-price series at a 2025 cutoff. Monthly labels and later-retrieved adjustments do not establish historical availability. The minimum static cash-sleeve design does not need return histories or ETF look-through.

## Required repairs and tests

- Reconcile FCFF and use internally consistent forecast tax, working capital and reinvestment. Trace material forecast drivers to dated evidence or explicit judgment.
- Recalculate WACC, including dated risk-free rate, ERP, beta, debt cost, tax and capital weights. Label book debt as a market-debt proxy; stress uncertain assumptions.
- Reconcile enterprise-to-equity bridge: cash and securities are not automatically all excess; show an explicit operating-liquidity reserve or partial-assets sensitivity and classify debt and other claims consistently. Do not double count.
- Keep lease treatment consistent with operating cash flows and debt convention. Avoid subtracting leases without corresponding adjustments.
- Reconcile forward diluted share denominator with period-end shares, awards and buybacks, or transparently bound the simplified convention and test share sensitivity.
- Show terminal-value share of enterprise value and a WACC/terminal-growth grid; reject WACC <= growth. Project 1 reports 74.57% terminal-value dependence, which must not be concealed.
- Separate the five-year holding horizon from the hypothetical downside repricing horizon; scenario values are not guaranteed market prices. Examine alternative defensible assumptions and explain reversals.
- Independently calculate base and downside FCFF/DCF, bridge and per-share value against preserved inputs, including boundary and invalid-input checks. Existing AI-assisted verification is prior evidence, not a new human-only check.
