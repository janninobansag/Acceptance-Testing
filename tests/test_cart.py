"""Eight cart cases for selected items, quantities, and navigation."""

from decimal import Decimal

import pytest

from utilities.helpers import cart_with_products

BACKPACK = "Sauce Labs Backpack"
LIGHT = "Sauce Labs Bike Light"


def test_TC_CART_001_open_cart(driver):
    """The cart link opens the Your Cart screen."""
    cart = cart_with_products(driver, (BACKPACK,))
    assert cart.wait_for_path("cart.html")
    assert cart.text(cart.TITLE) == "Your Cart"


@pytest.mark.regression
def test_TC_CART_002_selected_product(driver):
    """The chosen Backpack is shown in the cart."""
    cart = cart_with_products(driver, (BACKPACK,))
    assert cart.names() == [BACKPACK]


def test_TC_CART_003_product_price(driver):
    """The Backpack retains its inventory price in the cart."""
    cart = cart_with_products(driver, (BACKPACK,))
    assert cart.price_of(BACKPACK) == Decimal("29.99")


def test_TC_CART_004_remove_product(driver):
    """Removing the Backpack leaves the cart empty."""
    cart = cart_with_products(driver, (BACKPACK,))
    cart.remove(BACKPACK)
    assert cart.names() == []
    assert cart.wait_for_cart_count(0)
    assert not cart.is_visible(cart.CART_BADGE, timeout=1)


def test_TC_CART_005_remove_all_products(driver):
    """Removing two products clears every cart row and the badge."""
    cart = cart_with_products(driver, (BACKPACK, LIGHT))
    cart.remove(BACKPACK)
    cart.remove(LIGHT)
    assert cart.names() == []
    assert cart.wait_for_cart_count(0)


def test_TC_CART_006_continue_shopping(driver):
    """Continue Shopping returns to Products with the cart preserved."""
    cart = cart_with_products(driver, (BACKPACK,))
    cart.continue_shopping()
    assert cart.wait_for_path("inventory.html")
    assert cart.text(("css selector", "[data-test='title']")) == "Products"
    assert cart.wait_for_cart_count(1)


@pytest.mark.regression
def test_TC_CART_007_proceed_to_checkout(driver):
    """Checkout opens the customer information form."""
    cart = cart_with_products(driver, (BACKPACK,))
    cart.checkout()
    assert cart.wait_for_path("checkout-step-one.html")
    assert cart.text(("css selector", "[data-test='title']")) == "Checkout: Your Information"


def test_TC_CART_008_product_quantities(driver):
    """Each selected product has quantity 1 in the cart."""
    cart = cart_with_products(driver, (BACKPACK, LIGHT))
    assert cart.quantity_of(BACKPACK) == 1
    assert cart.quantity_of(LIGHT) == 1
