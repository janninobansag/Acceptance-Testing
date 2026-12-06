# Automation framework code

The source code follows the Page Object Model structure recommended by the assignment:

| Path | Purpose |
| --- | --- |
| `config/config.py` | SauceDemo URL, public test accounts, expected prices, wait duration |
| `pages/base_page.py` | Shared locators, navigation, clicks, waits, and exception handling |
| `pages/*_page.py` | Actions and data for each SauceDemo screen |
| `tests/test_*.py` | 50 Pytest cases grouped by feature |
| `utilities/helpers.py` | Reusable steps that prepare each test's starting state |
| `conftest.py` | Browser fixture, optional browser paths, and screenshot hook |
| `pytest.ini` | Test discovery and HTML report settings |
| `requirements.txt` | Required Python packages |

The local project root writes reports to `reports/` and images to `screenshots/`. The final ZIP copies these to `TEST_REPORTS/` and `SCREENSHOTS/`, and places the framework code in `SOURCE_CODE/`.

From the project root on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
```

The test names contain the case IDs from `PROJECT_MATERIALS/TEST_CASES/test_cases.csv`. Each test has a specific expected result and assertion. Login, sorting, and checkout validation cases use Pytest parametrization. The browser fixture gives each case a fresh session. The screenshot hook captures both passed and failed test states, using a worker ID and random suffix to keep filenames unique even during parallel execution.
