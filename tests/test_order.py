"""Order completion cases from the final module in the assignment."""

import pytest

from pages.complete_page import CompletePage
from utilities.helpers import checkout_overview


def completed_order(driver):
    """Create a complete order and return its confirmation page."""
    overview = checkout_overview(driver)
    overview.finish()
    complete = CompletePage(driver)
    assert complete.wait_for_path("checkout-complete.html")
    return complete


@pytest.mark.regression
def test_TC_ORD_001_complete_transaction(driver):
    """A successful order opens its confirmation page."""
    complete = completed_order(driver)
    assert complete.text(complete.HEADER) == "Thank you for your order!"


def test_TC_ORD_002_success_message(driver):
    """The confirmation explains that the order was dispatched."""
    complete = completed_order(driver)
    assert "dispatched" in complete.text(complete.MESSAGE).lower()


def test_TC_ORD_003_back_home(driver):
    """Back Home returns to Products from confirmation."""
    complete = completed_order(driver)
    complete.back_home()
    assert complete.wait_for_path("inventory.html")
    assert complete.text(("css selector", "[data-test='title']")) == "Products"
