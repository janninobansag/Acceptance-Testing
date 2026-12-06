# SauceDemo automated testing project

**Student:** Benz Tim, 3rd year

This student project uses Python, Selenium WebDriver, Pytest, and the Page Object Model to test [SauceDemo](https://www.saucedemo.com/). It has **50 automated cases** across the PDF's six major application modules. All 50 cases are documented in `PROJECT_MATERIALS/TEST_CASES/test_cases.csv`.

## Run it on Windows

Open PowerShell in the top-level project folder. On a fresh clone, run these lines one at a time:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
```

The last line runs all 50 cases. On later runs, use only that line. Add `--headless` if you do not want visible Chrome windows. Pytest updates `reports/test_report.html` automatically and captures a screenshot for each case in `screenshots/`, including failures. Open the HTML file in a browser to inspect detailed results.

For step-by-step instructions and troubleshooting, read [the user manual](PROJECT_MATERIALS/DOCUMENTATION/user_manual.md).

The [requirements checklist](PROJECT_MATERIALS/DOCUMENTATION/requirements_checklist.md) maps the PDF's code, evidence, documentation, and submission rules to the project files.

## Project folders

| Folder | Purpose |
| --- | --- |
| `config/` | Site URL, public test accounts, expected prices, and waits |
| `pages/` | Reusable Page Object classes |
| `tests/` | 50 Pytest cases grouped by feature |
| `utilities/` | Shared test setup helpers |
| `conftest.py` | Browser fixture and screenshot capture |
| `pytest.ini` and `requirements.txt` | Run settings and Python dependencies |
| `reports/` | Generated HTML report, XML result, and summary |
| `screenshots/` | Browser images named by case ID and result |
| `PROJECT_MATERIALS/` | Documentation, test case CSV, bug log, presentation, previous runs, and submission ZIP |

The project root follows the PDF's recommended automation framework layout. The ZIP in `PROJECT_MATERIALS/` follows the PDF's separate final-deliverables layout: code goes under `SOURCE_CODE/`, while `reports/` and `screenshots/` become `TEST_REPORTS/` and `SCREENSHOTS/`. The ZIP keeps `SECTION` as a placeholder in its required top-level folder name because that class code has not been supplied. Add the correct section before final submission. The PDF also asks for the GitHub repository link.

The assignment's minimums are **50 automated cases** and **40 documented cases**. This project contains and documents 50, meeting those counts. Keep the case CSV and summary aligned with the final run.

**GitHub repository:** https://github.com/janninobansag/Acceptance-Testing
