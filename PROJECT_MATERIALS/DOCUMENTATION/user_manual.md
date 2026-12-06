# User manual: run the tests on Windows

## First-time setup

Open PowerShell in the cloned repository's top-level `SauceDemo_Automation_project` folder. Install Python 3.x and Google Chrome first. Then type each command separately:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The first command creates a local Python environment. The second installs Selenium, Pytest, and pytest-html into that environment. If PowerShell shows `>>`, press Ctrl+C and enter one complete line at a time.

## Run all 50 cases

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

This command works without activating the environment. It displays PASS, FAIL, or ERROR beside each case and updates `reports/test_report.html`. The test hook writes separate browser images into `screenshots/`. Chrome opens visibly by default.

To run without visible Chrome windows, add `--headless`. To run only the small regression set, add `-m regression`. To run one module from the project root, add `tests\test_login.py` to the Pytest command.

## Review and record results

Open `reports/test_report.html` in a browser. Compare failures with the traceback and screenshot. After a full run, make sure `PROJECT_MATERIALS/TEST_CASES/test_cases.csv` and `reports/test_summary.md` reflect that same run before submitting. A failed script or browser setup is not automatically a SauceDemo defect; put only reproduced application issues in `PROJECT_MATERIALS/BUG_REPORTS/bug_report.csv`.

## Troubleshooting

If `pytest` is not recognized, use the full `.\.venv\Scripts\python.exe -m pytest -v` command above. If a driver cannot be found, install or update Chrome and try again. On managed computers with a separately installed Chrome and ChromeDriver, optional `CHROME_BINARY` and `CHROMEDRIVER_PATH` environment variables can point to their executable files.
