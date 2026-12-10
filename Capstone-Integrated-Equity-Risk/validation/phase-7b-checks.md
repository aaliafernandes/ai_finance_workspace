# Phase 7B checks — December 10, 2026

Executed with the existing workspace CPython 3.13.15 interpreter. `independent_forecast_reconstruction.py` rebuilt FY2026–FY2030 base and original downside forecasts from the historical CSV and separately transcribed approved assumptions. In each case, 35 component values matched rounded Project 1 reference files within USD 0.002m; all five FCFF values and terminal NOPAT matched saved capstone outputs within USD 0.00001m. The Project 1 reference files are copies, not independent results. The reconstruction does not import the production engine or execute the locked case. Both use the same historical inputs, so source independence is limited.

`finance_lease_diagnostic.py` used saved outputs, not a forecast run, to show a conditional debt/WACC-only sensitivity. Its assumptions and omitted finance-lease cash-flow schedule are documented in `docs/phase-7b-reconciliation.md`; it is not a fully validated correction and no approved output changed.

The full 16-test suite passed, including the known FAIL plus unrelated UNVERIFIED case and UI price-contradiction STOP; Streamlit's AppTest printed bare-mode warnings. AI comparison verification, independent arithmetic check for the approved AI-reviewed sensitivity, and the 70-row SEC transcription check passed. The preserved locked artifact's SHA-256 and saved path comparison passed without running the locked experiment.

These checks do not establish historical source timestamps, an isolated clean installation, a complete finance-lease-adjusted valuation, future performance, or instructor grading acceptance. The user has not yet completed the suggested personal ownership checks.
