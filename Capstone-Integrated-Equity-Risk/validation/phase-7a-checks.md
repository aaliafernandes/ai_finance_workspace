# Phase 7A checks — December 10, 2026

All commands used workspace-local CPython 3.13.15; no clean virtual environment was created. Existing installed versions: Streamlit 1.66.0, pandas 3.0.6, Altair 6.3.0. `pip check`: no broken requirements in that workspace environment. Direct dependencies are now pinned in `requirements.txt`; transitive resolution and clean installation remain untested.

- `validation/verify_fy2025_transcription.py`: 70 of 70 FY2025 copied statement rows matched a separate manually transcribed SEC reference. Both transcriptions were AI-assisted; not independent human verification.
- `validation/verify_locked_artifact.py`: preserved JSON matched original bytes, checked saved paths and reported status; no financial model run. SHA-256 `9e3cb7325b2cbe2f6fd0f99ac985c264b30a2544d0ee6e33f15be512cfa51634`.
- `validation/independent_check.py`: separate Decimal WACC, terminal, DCF, bridge, per-share and risk arithmetic PASS conditional on saved forecast outputs.
- `validation/check_ai_reviewed.py`: before/after DCF and risk formulas independently reconstructed from shared forecast rows PASS; this is not a separate forecast implementation.
- `python -B -m unittest discover -s tests -v`: 16 tests passed. Streamlit AppTest emitted bare-mode context warnings, but no test failed.

These checks do not establish exact historical Treasury publication, a pristine pre-run application snapshot, future outcomes or instructor grading acceptance. No locked experiment was rerun.
