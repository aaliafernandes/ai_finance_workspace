# Integrated Equity Valuation and Portfolio Risk Decision System

**AI use:** I used OpenAI Codex to assist with planning, development and documentation, and Purdue GenAI Studio and Claude for the evidence comparison documented in the AI record.

**Ownership and purpose:** I own the analysis and decisions. This is educational coursework, not investment advice.

**Status: Financial and manual-AI prototype.** Conditional scenario outputs and an application exist, but source timing, final documentation and an isolated clean run remain unverified. No final investment recommendation exists.

The planned system connects an Apple FCFF valuation and evidence-reviewed downside scenario to a hypothetical direct-equity position and portfolio-risk check. It uses a November 3, 2025 after-close information cutoff and does not assume execution at that close. See [mandate](docs/mandate.md), [architecture](docs/architecture.md), [data and valuation work](docs/data-and-valuation.md), [reuse and plan](docs/implementation-plan.md), and [acceptance checklist](docs/acceptance-checklist.md).

The five-year investment horizon is distinct from the immediate hypothetical repricing to downside intrinsic value. I selected a zero cash scenario return.

Never place credentials in the repository. `.env.example` contains an empty variable name only. The local ignore file excludes environment files, but ignore rules do not protect secrets that have already been tracked. Before any future commit, inspect staged files and scan for secrets without displaying them.

## Start on Windows

Install the standard CPython 3.13.15 Windows installer from [python.org](https://www.python.org/downloads/release/python-31315/), including the launcher and venv. From a clean clone's repository root in PowerShell:

```powershell
Set-Location .\Capstone-Integrated-Equity-Risk
py -3.13 --version
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -B validation/verify_fy2025_transcription.py
.\.venv\Scripts\python.exe -B validation/independent_forecast_reconstruction.py
.\.venv\Scripts\python.exe -B validation/independent_check.py
.\.venv\Scripts\python.exe -B validation/check_ai_reviewed.py
.\.venv\Scripts\python.exe -B validation/validate_ai_comparison.py
.\.venv\Scripts\python.exe -B validation/verify_locked_artifact.py
.\.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py
```

Open the local URL printed by Streamlit, ordinarily `http://localhost:8501`. If the launcher selects a different 3.13 patch, invoke the installed 3.13.15 executable explicitly. The exact dependency installation and clean virtual-environment run remain **unverified**: the available workspace interpreter lacks `venv`. See [Python setup](docs/windows-python-setup.md). No API key is needed for the manual fallback.

## Operate and interpret

Start at **Committee overview** for mandate, separate valuation/risk/evidence statuses and downloadable results. **Valuation & sensitivity** explains the DCF and permits a CSV download. **AI evidence review** displays the filing excerpt; load saved Gemma or extracted Claude JSON, or paste JSON manually. Loading does not verify or approve anything: verify the source and independently approve the margin inputs before calculating. The five inputs replace the previous downside path once; changing them clears the previous comparison. Use **Reset to approved case** to clear the review and restore the approved margin path. A conflicting portfolio reference price stops output until reconciled. **Sources & limitations** lists timing, source and modeling restrictions.

The [AI comparison](docs/ai-comparison-record.md) records actual responses, review, approved margin adjustment and reproducible output. It is not the locked changed-input record. The model is educational and conditional: it is not an executable-price study, a probability forecast or a final committee recommendation.
