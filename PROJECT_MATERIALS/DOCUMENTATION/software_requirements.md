# Software requirements specification

## System and objective

The system under test is the public SauceDemo practice store at https://www.saucedemo.com/. The objective is to verify the main shopping journey and selected invalid inputs with browser automation. The test environment uses Python, Selenium WebDriver, Pytest, Chrome, and pytest-html.

## Functional requirements

| ID | Requirement | Covered by |
| --- | --- | --- |
| FR-01 | Accept valid login and reject invalid, empty, or locked-out credentials with the appropriate message. | TC-LOGIN-001 to 007 |
| FR-02 | Show six products with the expected names, prices, descriptions, images, and details. | TC-PROD-001 to 004 and 012 to 014 |
| FR-03 | Add and remove products from inventory and sort by name or price in both directions. | TC-PROD-005 to 011 |
| FR-04 | Show cart items, prices, and quantities; support removal, continued shopping, and checkout. | TC-CART-001 to 008 |
| FR-05 | Accept valid customer information, explain missing required fields, and allow cancellation. | TC-CHK-001 to 010 |
| FR-06 | Show the selected order items and correct subtotal, tax, and total; allow Cancel or Finish. | TC-OVR-001 to 006 |
| FR-07 | Confirm completion, return to Products, log out, and deny direct inventory access afterward. | TC-ORD-001 to 005 |

## Non-functional and testing requirements

| ID | Requirement | Implementation |
| --- | --- | --- |
| NFR-01 | Tests should be repeatable and independent. | A fresh browser fixture is used for each case. |
| NFR-02 | Dynamic pages should be synchronized reliably. | Page classes use explicit `WebDriverWait` checks. |
| NFR-03 | Failures should have traceable evidence. | The screenshot hook names files by case ID, result, worker, and random suffix. |
| NFR-04 | Results should be readable. | Pytest generates a self-contained HTML report and a separate summary. |
| NFR-05 | The code should be maintainable and explainable. | Page Object classes, helpers, docstrings, and focused assertions. |

The expected catalog prices and 8% tax are checked against the public SauceDemo sample application's [inventory data](https://github.com/saucelabs/sample-app-web/blob/main/src/utils/InventoryData.js) and [order calculation](https://github.com/saucelabs/sample-app-web/blob/main/src/utils/orderCalculations.js). If the demo changes, investigate before calling a difference a defect.
