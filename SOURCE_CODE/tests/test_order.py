import pytest

from pages.complete_page import CompletePage
from utilities.helpers import checkout_overview


def completed_order(driver):
    overview = checkout_overview(driver)
    overview.finish()
    complete = CompletePage(driver)
    assert complete.wait_for_path("checkout-complete.html")
    assert complete.text(complete.HEADER) == "Thank you for your order!"
    return complete


@pytest.mark.regression
def test_TC_ORD_001_order_confirmation(driver):
    complete = completed_order(driver)
    assert "dispatched" in complete.text(complete.MESSAGE).lower()


def test_TC_ORD_002_back_home(driver):
    complete = completed_order(driver)
    complete.back_home()
    assert complete.wait_for_path("inventory.html")
    assert complete.text(("css selector", "[data-test='title']")) == "Products"
