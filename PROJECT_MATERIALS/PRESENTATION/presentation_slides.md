---
marp: true
theme: default
paginate: true
---

# SauceDemo automated testing

**Python + Pytest + Selenium WebDriver**

Benz Tim · 3rd year

---

# Project objective

Verify the main shopping journey on SauceDemo, a practice online store.

- 50 automated and documented test cases
- Six application modules
- Positive, negative, UI, data, boundary, and regression checks

---

# What the tests cover

| Module | Cases |
| --- | ---: |
| Login | 7 |
| Product inventory | 14 |
| Shopping cart | 8 |
| Checkout information | 10 |
| Checkout overview | 6 |
| Order completion and logout | 5 |

---

# How the framework works

1. A Pytest fixture opens a fresh Chrome browser.
2. Page Object classes find controls and perform actions.
3. Tests assert the expected result.
4. A screenshot hook saves evidence.
5. Pytest writes the HTML report.

---

# Login examples

**Positive:** `standard_user` reaches Products.

**Negative:** invalid credentials show a specific authentication error.

Parametrization runs different invalid inputs as separate cases.

---

# Inventory and cart examples

- Check all six names and their prices.
- Sort by name and by price in both directions.
- Add and remove products; verify the cart badge.
- Refresh after removal and verify the badge stays correct.
- Check item price and quantity in the cart.

---

# Checkout example

For Backpack and Bike Light:

- Item subtotal: **$39.98**
- Tax at 8%: **$3.20**
- Final total: **$43.18**

The tests also check missing customer information and Cancel/Finish actions.

---

# Final execution

| Result | Count |
| --- | ---: |
| Passed | **50** |
| Failed | 0 |
| Skipped | 0 |

**Pass rate: 100%** · Chrome headless · about 5 minutes 37 seconds

Open `reports/test_report.html` and match a case ID to its image in `screenshots/`.

---

# Investigating failures

An earlier Logout attempt timed out while opening the menu. The page class now checks that the menu opened and retries once. The corrected case and final full run passed.

No SauceDemo application defect was confirmed. The bug log contains no defect rows.

---

# Conclusion and next steps

The framework covers the required six modules with 50 automated cases and traceable evidence.

Future work: run in Firefox if available, investigate special demo accounts, and add more scenarios after changes to the application.

**Live demo:** run `pytest -v`, then open the HTML report.
