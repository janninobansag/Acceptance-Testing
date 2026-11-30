from decimal import Decimal

import pytest

from config.config import PRODUCT_PRICES
from pages.product_page import ProductPage
from utilities.helpers import login_standard

BACKPACK = "Sauce Labs Backpack"


def test_TC_PROD_001_product_listing(driver):
    page = login_standard(driver)
    assert page.text(page.TITLE) == "Products"
    assert page.product_names() == list(PRODUCT_PRICES)
    assert page.product_prices() == [Decimal(str(price)) for price in PRODUCT_PRICES.values()]


def test_TC_PROD_002_sort_names_A_to_Z(driver):
    page = login_standard(driver)
    page.sort_by("az")
    names = page.product_names()
    assert names == sorted(names)


@pytest.mark.regression
def test_TC_PROD_003_add_and_refresh(driver):
    page = login_standard(driver)
    page.add(BACKPACK)
    assert page.wait_for_cart_count(1)
    page.refresh()
    assert page.wait_for_cart_count(1)


def test_TC_PROD_004_remove_product(driver):
    page = login_standard(driver)
    page.add(BACKPACK)
    page.remove(BACKPACK)
    assert page.wait_for_cart_count(0)


def test_TC_PROD_005_product_detail_and_back(driver):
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
