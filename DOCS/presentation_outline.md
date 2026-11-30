# Short presentation outline: 20-case SauceDemo suite

Use your own words and replace bracketed fields with the results of your final run.

## Slide 1 - Project

Benz Tim, 3rd year, and the project title. Explain that SauceDemo is a practice online store and the project automates its shopping flow.

## Slide 2 - What was tested

Show the 20-case CSV: login 4, products 5, cart 3, checkout 3, overview 2, order 2, logout 1. Its Remarks column lists the screenshot paths. Mention one positive case and one negative case. The guideline asks for 50 automated cases; say clearly that this is a smaller 20-case version if the instructor permits it.

## Slide 3 - How the code works

Show `conftest.py`, one page class, and one test. Explain that the fixture opens and closes Chrome, the page class stores locators and actions, and an assertion checks the expected result. Explain why explicit waits are used.

## Slide 4 - Live demo

With the virtual environment active, run `pytest -v` from the project folder. It shows each case's result and updates the HTML report. Highlight the valid and invalid login cases and the shopping flow while the suite runs.

## Slide 5 - Screenshot evidence

Open `SCREENSHOTS` and `TEST_REPORTS/test_report.html`. Explain that each test saves a screenshot after its assertion and a short visual pause. PASS and FAIL images show the actual screen at capture time.

## Slide 6 - Results and conclusion

Show the actual [passed], [failed], [skipped], and [pass rate] from `TEST_REPORTS/test_summary.md`. Explain any failure as a test issue or verified application defect based on evidence. Recommend the additional cases you would add next.

## Questions to practice

- What does Pytest parametrization do in the login tests?
- Why does each test get a fresh browser?
- Why does a failure screenshot alone not prove an application bug?
- What is the difference between an explicit wait and the screenshot pause?
