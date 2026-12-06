# Assignment requirements checklist

This checklist maps the PDF's instructions to the current project. It distinguishes completed files from actions that require the student's own information or live presentation.

| PDF requirement | Project evidence | State |
| --- | --- | --- |
| At least 50 automated cases across six modules | `tests/` and 50 results in `reports/junit.xml` | Complete |
| At least 40 documented cases with required fields | 50 rows in `PROJECT_MATERIALS/TEST_CASES/test_cases.csv` | Complete |
| Page Object Model and reusable helpers | `pages/` and `utilities/helpers.py` | Complete |
| WebDriver setup, teardown, fixtures | `conftest.py` | Complete |
| ID, NAME, CSS, XPath locators | Login, inventory, and cart page classes | Complete |
| Browser get, Back, refresh; click and text entry | `BasePage`, inventory and checkout cases | Complete |
| Assertions, explicit waits, parametrization | Test modules and page classes | Complete |
| Exception handling | `BasePage.is_visible`, logout retry, screenshot capture | Complete |
| Automatic unique screenshots on failures | `pytest_runtest_makereport`; worker ID plus random suffix | Complete |
| HTML report and actual execution summary | `reports/test_report.html` and `test_summary.md` | Complete for final 50-case run |
| Positive, negative, UI, data, boundary, regression tests | 50-case CSV and `PROJECT_MATERIALS/DOCUMENTATION/test_plan.md` | Complete |
| Chrome and Firefox if available | Chrome full run; Firefox was not detected or run here | Conditional |
| SRS, plan, scenarios, technical docs, user manual | `PROJECT_MATERIALS/DOCUMENTATION/` | Complete |
| Bug report with severity and evidence fields | `PROJECT_MATERIALS/BUG_REPORTS/bug_report.csv`; no confirmed site defects | Complete |
| Presentation and live demonstration | `PROJECT_MATERIALS/PRESENTATION/` contains slides and speaking outline | Live presentation remains for student |
| Required submission ZIP folders | `PROJECT_MATERIALS/SauceDemo_STQA_Final_Project.zip` | Complete except class section |
| `FAMILYNAME_YR_SECTION_STQA_FINAL_PROJECT` folder name | ZIP uses `TIM_3_SECTION_STQA_FINAL_PROJECT` | Section code pending at student's request |
| GitHub repository link with current files | Repository URL in `README.md` | Current local changes still need the student's push |
| Student understands and explains own work | Code comments, docs, and practice questions | Student must review and present |

The PDF calls the in-framework folder tree a recommendation and separately specifies the final ZIP layout. The repository root follows the recommended framework layout. The ZIP separately maps code into `SOURCE_CODE/`, local `reports/` into `TEST_REPORTS/`, and local `screenshots/` into `SCREENSHOTS/`.
