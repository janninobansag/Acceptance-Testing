# Test plan

## Scope and objectives

Run 50 automated checks across login, product inventory, shopping cart, checkout information, checkout overview, and order completion/logout. Check normal shopping, rejected inputs, visible UI elements, price and quantity data, boundary inputs, and a small regression set.

## Resources and environment

One student tester uses Windows, VS Code, Python 3.x, Chrome, Selenium WebDriver, Pytest, pytest-html, and internet access to SauceDemo. Firefox support is available through `--browser=firefox` when Firefox and its driver are installed; Chrome is the primary browser. The public demo account is `standard_user` with the password supplied by SauceDemo.

## Work schedule

| Phase | Work |
| --- | --- |
| 1. Planning | Read the assignment, identify six modules, define requirements and 50 cases. |
| 2. Implementation | Build page classes, fixtures, helpers, and test scripts. |
| 3. Execution | Run the full suite and capture the HTML report and screenshots. |
| 4. Review | Investigate failures, update actual case results, bug log, and summary. |
| 5. Presentation | Demonstrate selected cases and explain the findings. |

## Method

Use one fresh browser for each case. Start each state-dependent case with reusable helper steps. Compare actual browser behavior with a specific expected result using assertions. Use explicit waits for page changes. The `regression` marker identifies a small flow that can be rerun after changes. Use blank, one-character, long, and unusual checkout inputs to exercise input boundaries.

SauceDemo does not publish a maximum length for its checkout fields. TC-CHK-009 uses 64 characters in each field as an exploratory upper-length probe; it should not be described as a verified application maximum.

## Entry and exit criteria

Start when dependencies are installed, Chrome can launch, and SauceDemo is reachable. Finish when all 50 cases have been attempted, the report and matching screenshots are reviewed, actual results are recorded, and any failure is classified as an application, script, or environment issue. The assignment's minimum is 50 automated cases and 40 documented cases; this project documents all 50.

## Risks and decisions

The public site and browser may change. Timing, a driver failure, or a blocked connection can cause automation errors. Such errors are investigated before a bug report is filed. The `problem_user`, `error_user`, and `visual_user` accounts intentionally demonstrate unusual behavior, so this suite uses `standard_user` for the main flow and `locked_out_user` for a defined negative case. Cross-browser execution is conditional on Firefox availability.
