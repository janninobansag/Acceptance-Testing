# SauceDemo project presentation and speaking outline

Use these slide points in your own words. Show the actual HTML report and CSV from the final run during the demonstration.

## Slide 1: Project

Benz Tim, 3rd year. State the full project title and explain that SauceDemo is a practice shopping site.

## Slide 2: Objectives and scope

Explain the six modules: login, inventory, cart, checkout information, overview, and order completion/logout. State that 50 automated cases are documented.

## Slide 3: Test plan and techniques

Describe positive and negative testing, UI/data checks, empty and unusual input, and the regression marker. Explain that each test begins with a fresh browser.

## Slide 4: Framework folders

Show the folder tree in `PROJECT_MATERIALS/DOCUMENTATION/project_documentation.md`. Explain `config`, `pages`, `tests`, `utilities`, and `conftest.py`.

## Slide 5: Page Object Model

Show `pages/login_page.py` and one login test. The page class finds controls and performs actions; the test asserts the expected outcome.

## Slide 6: Positive and negative login

Demonstrate valid login and a rejected login. The negative test checks the specific error message.

## Slide 7: Shopping flow

Demonstrate adding products, opening the cart, entering checkout data, checking subtotal/tax/total, and finishing an order.

## Slide 8: Results and evidence

Run `pytest -v`, open `reports/test_report.html`, and show a screenshot matched to its CSV test case ID. The final full run recorded 50 passed, 0 failed, 0 skipped, and a 100% pass rate in about 5 minutes 37 seconds.

## Slide 9: Defect analysis

Explain that a failed test can be an application issue, script issue, or environment issue. An earlier Logout test timed out because the menu click did not open the sidebar; the page class now waits for the sidebar and retries. The final run passed and no SauceDemo application defect was confirmed, so the bug log is empty.

## Slide 10: Conclusion and recommendations

Summarize what the 50 cases demonstrate and what remains to test. Mention optional Firefox coverage and special SauceDemo accounts as future investigation.

## Questions to practice

- Why are tests separated into page classes and test scripts?
- What does Pytest parametrization do for login and validation cases?
- Why use explicit waits instead of fixed delays?
- How do you know whether a failure is an application defect?
- How do screenshots and CSV rows match?
