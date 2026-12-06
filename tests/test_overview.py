"""Six checks for selected items, amounts, and final checkout actions."""

from decimal import Decimal, ROUND_HALF_UP

import pytest

from pages.complete_page import CompletePage
from utilities.helpers import checkout_overview

BACKPACK = "Sauce Labs Backpack"
LIGHT = "Sauce Labs Bike Light"


def test_TC_OVR_001_order_item_list(driver):
    """The overview contains exactly the two selected products."""
    page = checkout_overview(driver, (BACKPACK, LIGHT))
    assert set(page.names()) == {BACKPACK, LIGHT}
    assert len(page.names()) == 2


def test_TC_OVR_002_item_total(driver):
    """The subtotal equals the sum of the two product prices."""
    page = checkout_overview(driver, (BACKPACK, LIGHT))
    assert page.amount(page.SUBTOTAL) == Decimal("39.98")


def test_TC_OVR_003_tax_calculation(driver):
    """The displayed tax is 8 percent of the subtotal, rounded to cents."""
    page = checkout_overview(driver, (BACKPACK, LIGHT))
    subtotal = page.amount(page.SUBTOTAL)
    expected_tax = (subtotal * Decimal("0.08")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    assert page.amount(page.TAX) == expected_tax == Decimal("3.20")


def test_TC_OVR_004_final_total(driver):
    """The total is the displayed subtotal plus the displayed tax."""
    page = checkout_overview(driver, (BACKPACK, LIGHT))
    subtotal = page.amount(page.SUBTOTAL)
    tax = page.amount(page.TAX)
    assert page.amount(page.TOTAL) == subtotal + tax == Decimal("43.18")
    # Keep the checked total visible in the evidence screenshot.
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", page.visible(page.TOTAL))


def test_TC_OVR_005_cancel_checkout(driver):
    """Cancel from overview returns to inventory."""
    page = checkout_overview(driver)
    page.cancel()
    assert page.wait_for_path("inventory.html")
    assert page.text(("css selector", "[data-test='title']")) == "Products"


@pytest.mark.regression
def test_TC_OVR_006_finish_checkout(driver):
    """Finish reaches the order completion page."""
    page = checkout_overview(driver)
    page.finish()
    complete = CompletePage(driver)
    assert complete.wait_for_path("checkout-complete.html")
    assert complete.text(complete.HEADER) == "Thank you for your order!"
