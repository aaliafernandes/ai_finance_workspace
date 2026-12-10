# Windows standalone Python setup — not yet cold-run verified

Download the **Windows installer (64-bit)** for CPython 3.13.15 from https://www.python.org/downloads/release/python-31315/ . Select the standard installer, not the embeddable package; install the Python launcher, pip and standard library. Open a new PowerShell window:

```powershell
py -3.13 --version
Set-Location .\Capstone-Integrated-Equity-Risk
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -B src/run_phase3.py
.\.venv\Scripts\python.exe -B validation/independent_check.py
```

Activation is unnecessary. Run the commands from a clean clone's repository root. Confirm the interpreter reports 3.13.15; if the launcher selects another patch, invoke the installed 3.13.15 executable explicitly. The requirements file pins Streamlit, pandas and Altair; transitive dependencies are not fully pinned and a fresh install has not been verified. The run regenerates analytical outputs, not the locked changed-input experiment. Record a cold run only when actually performed; do not use the Project 1 embedded interpreter or commit `.venv` or credentials.
