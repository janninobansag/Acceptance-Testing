# Software testing project documentation

**Project title:** Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application

| Project detail | Value |
| --- | --- |
| Student | Benz Tim |
| Year | 3rd year |
| System under test | https://www.saucedemo.com/ |
| Test framework | Python, Selenium WebDriver, Pytest, Page Object Model |

## Purpose and scope

SauceDemo is a practice online store. This project checks the shopping flow from login through inventory, cart, checkout, order completion, and logout. The 50 automated cases cover the six application modules in the assignment. They include positive, negative, functional, UI, data validation, boundary input, and regression checks. No real payment or purchase occurs.

The detailed case records are in `PROJECT_MATERIALS/TEST_CASES/test_cases.csv`. Each row has its ID, purpose, preconditions, input, steps, expected result, actual result, status, and screenshot path. See [software_requirements.md](software_requirements.md), [test_plan.md](test_plan.md), and [test_scenarios.md](test_scenarios.md) for the SRS, plan, and module coverage. The real run totals are recorded in `reports/test_summary.md`.

## Framework architecture

The tests use the Page Object Model. A page class owns locators and browser actions; a test describes a behavior and asserts its expected result. `conftest.py` creates a fresh browser per test, closes it afterward, and captures an image with a unique case ID and run suffix. `utilities/helpers.py` creates starting states such as a cart with selected products. `config/config.py` stores the site URL, public demo account, prices, and wait duration.

```text
SauceDemo_Automation_project/
|-- config/                Site configuration
|-- pages/                 Page Object Model classes
|-- tests/                 Automated cases
|-- reports/               Generated HTML, JUnit, and summary
|-- screenshots/           Browser evidence
|-- utilities/             Reusable helpers
|-- conftest.py            Browser fixture and screenshot hook
|-- pytest.ini             Pytest and report settings
|-- requirements.txt       Python dependencies
|-- README.md              Setup and execution instructions
|-- .gitignore             Local file exclusions
|-- PROJECT_MATERIALS/     Documents, cases, bug log, slides, previous runs, ZIP
```

`PROJECT_MATERIALS/PREVIOUS_RUNS/`, Python virtual environments, and caches are local working files and are excluded from the submission archive. The ZIP uses the PDF's required top-level folder layout. Its section code remains a placeholder until the student supplies it.

The PDF's framework diagram recommends `reports/` and `screenshots/` beside the page classes. Its final submission layout requires separate `TEST_REPORTS/` and `SCREENSHOTS/` folders. The project root follows the recommended framework layout. The submission ZIP maps the framework files into `SOURCE_CODE/`, local `reports/` into `TEST_REPORTS/`, and local `screenshots/` into `SCREENSHOTS/`. `PROJECT_MATERIALS/DOCUMENTATION/code_structure.md` explains the framework files.

## Required automation concepts

| PDF concept | Where it appears |
| --- | --- |
| Chrome WebDriver setup and cleanup | `conftest.py` fixture |
| ID, NAME, CSS, XPath locators | `pages/` classes |
| Browser get, Back, refresh | `BasePage.open`, `go_back`, and `refresh` |
| Click and text entry | Page class methods such as `login` and `submit` |
| Assertions | All 50 cases in `tests/` |
| Explicit waits | `BasePage` methods using `WebDriverWait` |
| Pytest parametrization | Login, sorting, and required-field cases |
| Exception handling | `BasePage.is_visible`, the logout retry, and screenshot hook |
| Unique failure screenshots | `pytest_runtest_makereport` in `conftest.py` |
| Self-contained HTML report | `pytest.ini` and pytest-html |

The screenshot pause is configurable and only lets the page settle for evidence. It is not used to decide whether a test passes. Assertions rely on explicit waits and actual browser state.

## Evidence and defect handling

The report in `reports/test_report.html` is created by Pytest and includes embedded screenshots. The separate images in `screenshots/` support the case records. A failure image shows the browser at the moment of failure; the traceback and reproduction steps are needed to decide whether the problem is in SauceDemo, the script, or the environment.

Only confirmed application issues belong in `PROJECT_MATERIALS/BUG_REPORTS/bug_report.csv`. The CSV follows the PDF's bug template: ID, module, title, severity, priority, steps, expected result, actual result, evidence, and status. Special SauceDemo accounts can have intentional behavior, so their differences are investigated before being called defects.

## Presentation

The slides and speaking outline are in `PROJECT_MATERIALS/PRESENTATION/`. The demonstration should show `pytest -v`, positive and negative login, inventory/cart/checkout flow, the HTML report, and how failures and confirmed defects are handled.
