# Test scenarios and case coverage

The detailed steps, data, expected results, actual results, statuses, and screenshot paths for every case are in `PROJECT_MATERIALS/TEST_CASES/test_cases.csv`.

| PDF module | Cases | Scenario groups |
| --- | ---: | --- |
| Login and Authentication | 7 | Valid, invalid username/password, empty fields, locked account |
| Product Inventory | 14 | Load, count, names, prices, add/remove, four sort orders, descriptions, images, details |
| Shopping Cart | 8 | Open, selected item, price, remove one/all, continue, checkout, quantities |
| Checkout Information | 10 | Valid, three missing fields, all empty, numeric code, cancel, minimum, long, unusual input |
| Checkout Overview | 6 | Item list, subtotal, tax, total, cancel, finish |
| Order Completion and Logout | 5 | Confirmation, success message, Back Home, logout, access denial |
| **Total** | **50** | Six application modules |

Cases TC-PROD-012 to 014, TC-CART-008, and TC-CHK-007 to 010 extend the PDF's suggested list so the suite reaches its required 50 automated cases. All 50 are documented in the CSV. The case IDs also appear in Pytest result names and screenshot filenames to make evidence easy to match.
