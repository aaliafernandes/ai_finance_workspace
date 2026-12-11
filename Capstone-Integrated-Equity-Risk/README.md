# Integrated Equity Valuation and Portfolio Risk Decision System

**AI use:** I used ChatGPT for planning, explanations and review; OpenAI Codex for planning, development and documentation; and Purdue GenAI Studio and Claude for the evidence comparison documented in the AI record.

**Ownership and purpose:** I own the analysis and decisions. This is educational coursework, not investment advice.

**Status: Financial and manual-AI prototype.** Conditional outputs and my approved committee recommendation exist; a same-machine clean-clone run has been partially verified. Source timing, remaining clean-run interactions and submission checks remain open.

This system connects an Apple valuation and evidence-reviewed downside scenario to a hypothetical direct-equity position and portfolio-risk check. Its information cutoff is November 3, 2025, 11:59 p.m. Eastern; it does not assume execution at that day's close.

## Start here

- [Decision memo](docs/decision-memo.md) — my conditional portfolio action, system disposition and reversal triggers.
- [Executed results](outputs/committee-executed-results.md) — inputs, computed values, status and limitations without running code.
- [Validation and AI use](docs/validation-and-ai-use.md) — my checks and reflections, actual AI comparison, locked experiment, sensitivities and reproducibility.
- [Launch post](docs/launch-post.md) — the project story and what I learned.
- [Submission manifest](docs/submission-manifest.md) — locations, recording requirements and access status.

My recorded presentations and supplied cleaned transcripts are: [Video 1 — Developing the System with AI (5:25)](https://youtu.be/eoN507glLWo?si=phjlBB6inLyL196t), [Video 2 — Technical Architecture and Validation (10:27)](https://youtu.be/MVlSypy9-Wo?si=l-PmN8Ivh5hWe7vf), and [Video 3 — Investment Committee Presentation (6:06)](https://youtu.be/5KvN2P4KDjU?si=VQVbTvl-JFZ2t_5E). The [manifest](docs/submission-manifest.md) links the transcripts and explains unverified corrections and access. Video 2 exceeds its 10:00 limit by 27 seconds.

For supporting evidence, see the [mandate](docs/mandate.md), [source manifest](docs/source-manifest.md), [AI comparison](docs/ai-comparison-record.md), [locked experiment](validation/locked-changed-input-post-experiment.md) and [combined sensitivity](validation/combined-downside-sensitivity.md). `docs/` also retains clearly labeled earlier planning and audit history; the primary records above are the starting point. Source extracts and model outputs are in `data/` and `outputs/`, application code in `app/` and `src/`, tests in `tests/`, and supporting checks in `validation/`.

The five-year investment horizon is distinct from the immediate hypothetical repricing to downside intrinsic value. I selected a zero cash scenario return.

The [visible executed results](outputs/committee-executed-results.md) show the approved historical baseline, inputs, separate statuses, conditional committee recommendation and limitations without running code. Generate a fresh report with `python -B src/generate_visible_results.py`; it recomputes the approved baseline and checks saved reference outputs, and does not run the locked experiment.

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

Open the local URL printed by Streamlit; it may select a different port if 8501 is occupied. A same-machine local clone at commit `a723f1e92b0ede8421744a5504ba720eb4767d2a` was tested with Python 3.13.17, rather than the recommended 3.13.15: dependency installation, `pip check`, the automated checks and a two-tab manual launch passed. The other tabs and downloads were not retested in that clean clone, and 3.13.15 and a separate-machine/remote-clone cold run remain unverified. Direct packages are pinned; pip resolves transitive dependencies. See [clean-run record](validation/clean-run-preparation.md) and [Python setup](docs/windows-python-setup.md). No API key is needed for the manual fallback.

## Operate and interpret

Start at **Committee overview** for mandate, separate valuation/risk/evidence statuses and downloadable results. **Valuation & sensitivity** explains the DCF and permits a CSV download. **AI evidence review** displays the filing excerpt; load saved Gemma or extracted Claude JSON, or paste JSON manually. Loading does not verify or approve anything: verify the source and independently approve the margin inputs before calculating. The five inputs replace the previous downside path once; changing them clears the previous comparison. Use **Reset to approved case** to clear the review and restore the approved margin path. A conflicting portfolio reference price stops output until reconciled. **Sources & limitations** lists timing, source and modeling restrictions.

The [AI comparison](docs/ai-comparison-record.md) records actual responses, review, approved margin adjustment and reproducible output. It is not the locked changed-input record. My [committee recommendation](docs/decision-memo.md) is conditional; the model is educational and is not an executable-price study or probability forecast.
