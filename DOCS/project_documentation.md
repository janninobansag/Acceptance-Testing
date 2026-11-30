# Software testing project documentation

**Title:** Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application  
| Project detail | Value |
| --- | --- |
| Student | Benz Tim |
| Year | 3rd year |
| System under test | https://www.saucedemo.com/ |

## 1. Purpose and scope

This 20-case suite checks the main shopping journey and selected negative inputs: login, product inventory, cart, checkout information, order overview, order completion, and logout. SauceDemo is a practice store; no real purchase or payment is made.

The supplied assignment specifies at least 50 automated tests and 40 documented tests. This smaller version was requested to make the oral explanation manageable and falls below those assignment minimums.

## 2. Software requirements

| ID | Functional requirement | Test case IDs |
| --- | --- | --- |
| FR-01 | Valid credentials open Products; invalid, empty, and locked-out credentials show errors. | TC-LOGIN-001 to 004 |
| FR-02 | Inventory displays six expected names and prices, supports sorting, adding, removing, and product details. | TC-PROD-001 to 005 |
| FR-03 | Cart shows the selected item, price, and quantity; removal and checkout navigation work. | TC-CART-001 to 003 |
| FR-04 | Valid checkout information advances; missing first name and postal code show errors. | TC-CHK-001 to 003 |
| FR-05 | Order overview shows correct items, subtotal, tax, total, and Cancel behavior. | TC-OVR-001 to 002 |
| FR-06 | Finish shows confirmation; Back Home returns to Products. | TC-ORD-001 to 002 |
| FR-07 | Logout returns to login and denies direct inventory access. | TC-OUT-001 |

Non-functional checks: each case uses a fresh browser; page transitions use explicit waits; each test saves a uniquely named PASS or FAIL screenshot; pytest-html creates a report with embedded images. These checks are implemented in `SOURCE_CODE/conftest.py` and the page classes.

Expected product prices and 8% tax are based on Sauce Labs' public [inventory data](https://github.com/saucelabs/sample-app-web/blob/main/src/utils/InventoryData.js) and [order calculation](https://github.com/saucelabs/sample-app-web/blob/main/src/utils/orderCalculations.js). If the site changes, investigate the expected values before calling the difference a bug.

## 3. Test plan

**Tester and resources:** One student, Windows computer, Python 3.10+, Chrome, Selenium, Pytest, pytest-html, and internet access. Firefox is optional.

**Entry criteria:** Chrome launches, dependencies install, and SauceDemo is reachable. **Exit criteria:** All 20 cases attempted, results recorded, screenshots reviewed, and any failure investigated.

**Method:** Page Object Model classes hold browser interactions. Tests use assertions to compare actual behavior with expected results. Pytest fixtures create and close each browser. Login error cases use parametrization. `WebDriverWait` handles dynamic pages. The optional screenshot pause is for evidence capture only; it is not used to decide whether a feature passes.

**Risk:** A public demo site's response or content can change. A timeout, stale element, or failed click can come from automation timing, so a failed test is investigated before reporting a site defect.

## 4. Test scenarios and test cases

The 20 detailed cases are in `TEST_CASES/test_cases.csv`. The Remarks column points to the corresponding files in `SCREENSHOTS`. Their groups are: login (4), inventory (5), cart (3), checkout information (3), overview (2), order (2), logout (1). They include positive, negative, UI, data validation, and regression examples.

## 5. Framework architecture

`SOURCE_CODE/conftest.py` owns Chrome setup, teardown, and screenshot evidence. `config/config.py` contains the base URL, public test credentials, expected prices, and wait duration. `pages/` contains reusable actions for each screen. `utilities/helpers.py` creates common starting states, such as a cart with a product or an order overview. Seven `test_*.py` modules group the 20 assertions by feature.

### Project folder tree

```text
Acceptance-Testing/
|-- SOURCE_CODE/                 Python automation framework
|   |-- config/                 Site URL, test credentials, and expected values
|   |-- pages/                  Reusable page actions and element locators
|   |-- tests/                  The 20 automated test cases
|   |-- utilities/              Helpers for shared test setup
|   |-- conftest.py             Browser setup, cleanup, and screenshots
|   |-- pytest.ini              Test settings when running from SOURCE_CODE
|   `-- requirements.txt        Required Python packages
|-- DOCS/                        Project documentation and presentation outline
|-- TEST_CASES/                  Test case CSV with screenshot paths
|-- TEST_REPORTS/                HTML test report and result summary
|-- SCREENSHOTS/                 Images captured during the tests
|-- BUG_REPORTS/                 Log for confirmed application defects
|-- PREVIOUS_RUNS/               Older run evidence kept outside the submission ZIP
|-- README.md                    Simple setup and run instructions
|-- pytest.ini                   Test settings when running from the project root
`-- SauceDemo_STQA_Final_Project.zip  Submission package
```

The local virtual environment (`.venv`) and cache folders contain generated files and are omitted from the tree and submission ZIP.

The suite uses ID, NAME, CSS, and XPath locators. It demonstrates `get()`, browser Back, refresh, click, text entry, assertions, waits, fixtures, parametrization, and Selenium exception handling. Browser Back is used in TC-PROD-005 and refresh in TC-PROD-003.

## 6. Run, evidence, and defect handling

From `SOURCE_CODE`, run:

```text
pytest -v
```

The Pytest configuration automatically updates `TEST_REPORTS/test_report.html` on each run. Use `--headless` for a background run. The screenshots in `SCREENSHOTS` and the embedded report images show the browser after each test's assertion. PASS means the assertion completed successfully. FAIL means the screenshot shows the browser state at the error; it is **not** proof that the application is defective.

Record the actual totals in `TEST_REPORTS/test_summary.md`. Review any FAIL screenshot and traceback, reproduce the issue, then record a verified site defect in `BUG_REPORTS/bug_report.csv` with steps, expected and actual behavior, severity, and evidence. Do not classify test script or environment failures as site bugs.

## 7. Presentation and next steps

The presentation outline is in `DOCS/presentation_outline.md`. Be ready to explain one positive and one negative login case, a page class, the browser fixture, the screenshot pause, and one complete shopping flow. For broader coverage after the presentation, add the omitted scenarios: invalid password, empty last name, other sort modes, continue shopping, and more access-control checks.
