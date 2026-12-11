# Clean-run preparation — December 10, 2026

## Step 1 — launcher availability passed, exact version pending

The user reports running `py -3.13 --version` in a new PowerShell window on December 10, 2026; the exact reported output was `Python 3.13.17`. The user then ran `py -0p` and reported one registered installation: `-V:3.13 * C:\Users\ferna\AppData\Local\Programs\Python\Python313\python.exe`. The assistant separately confirmed `Python 3.13.17` by executing that interpreter outside the workspace sandbox with approval; this was not an independent run of the launcher command. The project currently targets **CPython 3.13.15**, so the exact-version match has not passed and 3.13.17 compatibility has not yet been tested in a clean environment. The user requested testing with 3.13.17; record it explicitly as a patch-version deviation rather than claiming an exact 3.13.15 test.

The existing working project must be preserved. At the initial check, a separate clean clone had not yet been created and the working project contained uncommitted updates, including personal-verification records and the lease disclosure; a clone of the then-current remote commit would not include those updates. A local commit is needed to preserve those changes for the clean clone. No clean installation, dependency install, validation or cold run has been marked passed.

## Step 2 — separate local clone prepared

On December 10, the assistant committed the capstone-only working updates locally as `a723f1e92b0ede8421744a5504ba720eb4767d2a` and created a separate local clone at `C:\Users\ferna\Documents\ai-finance-workspace\capstone-clean-test`. The clone's HEAD matched that commit and `git status --short` was empty immediately after cloning. The commit has not been pushed. The original double-extension downloaded artifact remains in the working project; its byte-preserved validation copy is tracked in the clone. This local clone proves a clean checkout of that local commit, not remote availability or an installed environment. This subsequent note is in the working project and is not part of the tested snapshot. Python 3.13.17 is a deliberate patch-version deviation from the 3.13.15 target; compatibility remains untested.

## Step 3 — virtual environment created

On December 10, the user reported successfully running the three requested PowerShell commands in the separate clone and creating `.venv` without errors. The user reported that `.\.venv\Scripts\python.exe --version` returned exactly `Python 3.13.17`. Step 3 is recorded as passed based on the user's report. This does not establish dependency installation, application compatibility or a README-only cold run.

## Step 4 — dependency installation

On December 10, the assistant ran `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` in the separate clone's capstone directory. The command exited successfully (code 0) and reported installing the pinned direct dependencies Streamlit 1.66.0, pandas 3.0.6 and Altair 6.3.0 on Python 3.13.17. This confirms installation, not application compatibility or a completed cold run. A dependency consistency check and application and validation tests remain pending; Python 3.13.15 has not been tested in this environment. Transitive dependencies are resolved by pip rather than fully pinned in the requirements file.

## Step 5 — dependency consistency passed

On December 10, the user personally ran `.\.venv\Scripts\python.exe -m pip check` in the separate clone and reported the exact output `No broken requirements found.` Step 5 is passed based on the user's report; this does not establish that the application or validation suite runs successfully.

## Step 6 — README automated checks in clean virtual environment

On December 10 the assistant ran the README unittest command and all six listed validation scripts using the separate clone at local commit `a723f1e92b0ede8421744a5504ba720eb4767d2a`, with its Python 3.13.17 virtual environment. Every command returned exit code 0:

| README command | Actual result and scope |
| --- | --- |
| `python -B -m unittest discover -s tests -v` | 16 tests passed. Streamlit emitted missing ScriptRunContext warnings during bare-mode app tests; the warnings explicitly say they can be ignored in bare mode. |
| `python -B validation/verify_fy2025_transcription.py` | 70 copied statement rows matched a separately transcribed set; both transcriptions were AI-assisted. |
| `python -B validation/independent_forecast_reconstruction.py` | Both scenarios' 35 annual components matched saved rounded references; FCFF and terminal NOPAT matched saved outputs. Conditional on common inputs and assumptions. |
| `python -B validation/independent_check.py` | Decimal arithmetic checks passed for WACC, DCFs, bridges, per-share values and risk; conditional on inputs and terminal economics. |
| `python -B validation/check_ai_reviewed.py` | Reviewed DCF and risk formulas matched, using shared forecast rows. |
| `python -B validation/validate_ai_comparison.py` | Gemma raw JSON passed; Claude raw strict JSON failed as expected, while the labeled extraction matched and passed the schema/quotation checks. |
| `python -B validation/verify_locked_artifact.py` | Preserved artifact hash `9e3cb7325b2cbe2f6fd0f99ac985c264b30a2544d0ee6e33f15be512cfa51634` and saved comparisons passed. The original double-extension download is absent from the clone, so the script verified the preserved hash only. It did not execute the locked model case. |

These automated results do not establish a successful interactive app cold run, test Python 3.13.15, establish actual remote availability of the local commit, or resolve source timing and financial limitations. The clone README's statement that installation is unverified is stale in light of Steps 3–6; it remains unchanged in the tested snapshot. The clone was not modified to update the record.

## Step 7 — clean-clone launch and partial manual inspection

The user reported on December 10 that the README launch opened on `http://localhost:8502` without visible errors; the Committee Overview and Valuation & Sensitivity tabs showed financial outputs matching the approved baseline, and the finance-lease warning was visible. The assistant independently inspected the port listener: PID 35732's command line invoked the clean clone's `.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py`. Windows identified its executable as the registered Python 3.13 installation. The launch and the two reported tab checks passed. The other two tabs, downloads, a different machine, a remote clone and Python 3.13.15 were not checked during this clean run. Dependency resolution included unpinned transitive packages. This is a partial same-machine reproducibility check, not a complete independent cold-user acceptance test.

### Earlier workspace-only preparation (superseded by Steps 1–7 above)

Initially there was no clean run in this execution process; the workspace Python 3.13.15 lacked `venv` and `virtualenv`. Its installed direct package versions matched `requirements.txt`: Streamlit 1.66.0, pandas 3.0.6, Altair 6.3.0. The README uses a local `.venv` and no absolute workspace path. The later user-created standard 3.13.17 venv and its partial clean-clone run are documented above.

The README's unittest command and six read-only validation scripts were executed with the existing workspace interpreter on Dec. 10: 16 tests passed, as did 70-row transcription, independent base/downside forecast, conditional DCF/risk arithmetic, approved AI comparison, source quote/schema, and preserved locked artifact checks. This did not install packages in a new environment and did not rerun the locked case. The independent forecast uses saved baseline and original downside reference files; the locked artifact check only reads and compares preserved files.

For a broader README-only cold run: use a remotely accessible clean clone at a specified commit, follow the README without workspace dependencies, record the environment, first failure and resolution, dependency versions and remaining app interaction/download checks. The run above used 3.13.17; exact 3.13.15 behavior is unverified. The raw original double-extension download need not exist in the clean clone; the committed preserved validation copy is the evidence. Do not alter or rerun the locked experiment. Subsequent working changes are not part of the tested snapshot.
