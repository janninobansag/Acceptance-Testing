from decimal import Decimal, ROUND_HALF_UP

from utilities.helpers import checkout_overview

BACKPACK = "Sauce Labs Backpack"
LIGHT = "Sauce Labs Bike Light"


def test_TC_OVR_001_order_totals(driver):
    page = checkout_overview(driver, (BACKPACK, LIGHT))
    assert set(page.names()) == {BACKPACK, LIGHT}
    subtotal = page.amount(page.SUBTOTAL)
    tax = page.amount(page.TAX)
    total = page.amount(page.TOTAL)
    assert subtotal == Decimal("39.98")
    assert tax == (subtotal * Decimal("0.08")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    assert total == subtotal + tax
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", page.visible(page.TOTAL))


def test_TC_OVR_002_cancel_checkout(driver):
    page = checkout_overview(driver)
    page.cancel()
    assert page.wait_for_path("inventory.html")
    assert page.text(("css selector", "[data-test='title']")) == "Products"
