"""Checks for viewing, removing, and checking out cart items."""

from decimal import Decimal

import pytest

from utilities.helpers import cart_with_products

BACKPACK = "Sauce Labs Backpack"


@pytest.mark.regression
def test_TC_CART_001_selected_product(driver):
    """The cart should show the selected item's name, price, and quantity."""
    cart = cart_with_products(driver, (BACKPACK,))
    assert cart.names() == [BACKPACK]
    assert cart.price_of(BACKPACK) == Decimal("29.99")
    assert cart.quantity_of(BACKPACK) == 1


def test_TC_CART_002_remove_product(driver):
    """Removing the item should leave an empty cart."""
    cart = cart_with_products(driver, (BACKPACK,))
    cart.remove(BACKPACK)
    assert cart.names() == []
    assert cart.wait_for_cart_count(0)


@pytest.mark.regression
def test_TC_CART_003_proceed_to_checkout(driver):
    """Checkout should open the customer information page."""
    cart = cart_with_products(driver, (BACKPACK,))
    cart.checkout()
    assert cart.wait_for_path("checkout-step-one.html")
    assert cart.text(("css selector", "[data-test='title']")) == "Checkout: Your Information"
