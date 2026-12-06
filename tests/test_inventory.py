"""Fourteen checks for product listings, sorting, images, and cart controls."""

from decimal import Decimal

import pytest

from config.config import PRODUCT_PRICES
from pages.product_page import ProductPage
from utilities.helpers import login_standard

BACKPACK = "Sauce Labs Backpack"
LIGHT = "Sauce Labs Bike Light"
EXPECTED_NAMES = set(PRODUCT_PRICES)


def test_TC_PROD_001_inventory_page_loads(driver):
    """A successful login opens the Products page."""
    page = login_standard(driver)
    assert page.wait_for_path("inventory.html")
    assert page.text(page.TITLE) == "Products"


def test_TC_PROD_002_product_count(driver):
    """The inventory contains the six expected products."""
    page = login_standard(driver)
    assert len(page.product_names()) == 6


def test_TC_PROD_003_product_names(driver):
    """Every known product name is visible once."""
    page = login_standard(driver)
    names = page.product_names()
    assert len(names) == len(set(names)) == 6
    assert set(names) == EXPECTED_NAMES


def test_TC_PROD_004_product_prices(driver):
    """Each product has the price expected for its name."""
    page = login_standard(driver)
    observed = dict(zip(page.product_names(), page.product_prices()))
    expected = {name: Decimal(str(price)) for name, price in PRODUCT_PRICES.items()}
    assert observed == expected


@pytest.mark.regression
def test_TC_PROD_005_add_one_product(driver):
    """Adding one product changes the cart badge to 1."""
    page = login_standard(driver)
    page.add(BACKPACK)
    assert page.wait_for_cart_count(1)


def test_TC_PROD_006_add_multiple_products(driver):
    """Two different products change the cart badge to 2."""
    page = login_standard(driver)
    page.add(BACKPACK)
    page.add(LIGHT)
    assert page.wait_for_cart_count(2)


def test_TC_PROD_007_remove_from_inventory(driver):
    """Removing one of two products keeps the badge at 1 after refresh."""
    page = login_standard(driver)
    page.add(BACKPACK)
    page.add(LIGHT)
    page.remove(BACKPACK)
    assert page.wait_for_cart_count(1)
    page.refresh()
    assert page.wait_for_cart_count(1)


@pytest.mark.parametrize("case_id,sort_code,reverse", [
    pytest.param("TC-PROD-008", "az", False, id="TC-PROD-008"),
    pytest.param("TC-PROD-009", "za", True, id="TC-PROD-009"),
])
def test_name_sorting(driver, case_id, sort_code, reverse):
    """Name sorting follows the selected ascending or descending order."""
    page = login_standard(driver)
    page.sort_by(sort_code)
    page.wait.until(lambda _: page.product_names() == sorted(page.product_names(), reverse=reverse))
    assert page.product_names() == sorted(EXPECTED_NAMES, reverse=reverse), case_id


@pytest.mark.parametrize("case_id,sort_code,reverse", [
    pytest.param("TC-PROD-010", "lohi", False, id="TC-PROD-010"),
    pytest.param("TC-PROD-011", "hilo", True, id="TC-PROD-011"),
])
def test_price_sorting(driver, case_id, sort_code, reverse):
    """Price sorting follows the selected low or high first order."""
    page = login_standard(driver)
    page.sort_by(sort_code)
    page.wait.until(lambda _: page.product_prices() == sorted(page.product_prices(), reverse=reverse))
    assert page.product_prices() == sorted((Decimal(str(p)) for p in PRODUCT_PRICES.values()), reverse=reverse), case_id


def test_TC_PROD_012_product_descriptions(driver):
    """All six product cards show a nonempty description."""
    page = login_standard(driver)
    assert len(page.descriptions()) == 6
    assert all(description.strip() for description in page.descriptions())


def test_TC_PROD_013_product_images(driver):
    """All product card images have loaded in the browser."""
    page = login_standard(driver)
    assert all(page.product_image_loaded(name) for name in EXPECTED_NAMES)


def test_TC_PROD_014_product_detail_and_back(driver):
    """The Backpack detail agrees with inventory and Back restores Products."""
    page = login_standard(driver)
    page.open_product(BACKPACK)
    detail = ProductPage(driver)
    assert detail.wait_for_path("inventory-item.html")
    assert detail.text(detail.NAME) == BACKPACK
    assert detail.price() == Decimal("29.99")
    assert detail.text(detail.DESCRIPTION).strip()
    detail.go_back()
    assert page.wait_for_path("inventory.html")
    assert page.text(page.TITLE) == "Products"
