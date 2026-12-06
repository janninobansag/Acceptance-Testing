"""Reusable setup steps that bring tests to the page they need."""

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from config.config import PASSWORD, STANDARD_USER


def login_standard(driver):
    """Log in with the public standard user and return the inventory page."""
    page = LoginPage(driver)
    page.open()
    page.login(STANDARD_USER, PASSWORD)
    assert page.wait_for_path("inventory.html")
    inventory = InventoryPage(driver)
    assert inventory.text(inventory.TITLE) == "Products"
    return inventory


def cart_with_products(driver, names):
    """Start with a fresh login, add named items, and open the cart."""
    inventory = login_standard(driver)
    for name in names:
        inventory.add(name)
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.wait_for_path("cart.html")
    cart.wait.until(lambda _: cart.text(cart.TITLE) == "Your Cart")
    return cart


def checkout_information(driver, names=("Sauce Labs Backpack",)):
    """Bring a test to the customer information form."""
    cart = cart_with_products(driver, names)
    cart.checkout()
    page = CheckoutPage(driver)
    assert page.wait_for_path("checkout-step-one.html")
    return page


def checkout_overview(driver, names=("Sauce Labs Backpack",)):
    """Fill valid customer details so a test can inspect the order overview."""
    checkout = checkout_information(driver, names)
    checkout.submit("Alex", "Student", "12345")
    page = OverviewPage(driver)
    assert page.wait_for_path("checkout-step-two.html")
    return page
