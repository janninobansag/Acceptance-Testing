# SauceDemo automated testing project (20 cases)

This student project uses Python, Selenium WebDriver, Pytest, and Page Object Model classes to test [SauceDemo](https://www.saucedemo.com/). The 20 cases cover login, products, cart, checkout, order completion, and logout.

## Run it on Windows

With the virtual environment active, open PowerShell in the project folder or `SOURCE_CODE` and run:

```powershell
pytest -v
```

If `.venv` does not exist yet, run these first:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

For a run without visible Chrome windows, add `--headless`. Each case opens a fresh browser. `pytest -v` automatically updates `TEST_REPORTS/test_report.html` and saves a screenshot for each passed or failed case in `SCREENSHOTS`. A screenshot is taken after the test checks its result, after the page finishes loading, and after a default 1.2-second visual pause. Use `--screenshot-delay=2` for a longer pause. A failed-case image records the **actual browser state**, even when it differs from the expected result.

The 20 test cases are in `TEST_CASES/test_cases.csv`. Its Remarks column gives the path to each screenshot in `SCREENSHOTS`.

The project documentation and presentation outline are both in `DOCS`.

## Submission note

The supplied project guidelines require **at least 50 automated cases** and **at least 40 documented cases**. This 20-case version follows the requested smaller scope and does **not** meet those minimum counts. Ask the instructor whether a smaller project is acceptable before submitting it for grading.

Replace the name/year/section folder placeholder with your own details, explain the code in your own words, and use only the results from your actual final run. The old 71-case run evidence is stored in `PREVIOUS_RUNS` outside the submission ZIP.
