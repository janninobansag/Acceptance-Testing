"""Checks the confirmation shown after finishing an order."""

import pytest

from pages.complete_page import CompletePage
from utilities.helpers import checkout_overview


def completed_order(driver):
    """Create one order so both confirmation tests start in the same state."""
    overview = checkout_overview(driver)
    overview.finish()
    complete = CompletePage(driver)
    assert complete.wait_for_path("checkout-complete.html")
    assert complete.text(complete.HEADER) == "Thank you for your order!"
    return complete


@pytest.mark.regression
def test_TC_ORD_001_order_confirmation(driver):
    """A finished order should show a thank-you and dispatch message."""
    complete = completed_order(driver)
    assert "dispatched" in complete.text(complete.MESSAGE).lower()


def test_TC_ORD_002_back_home(driver):
    """Back Home should return from confirmation to Products."""
    complete = completed_order(driver)
    complete.back_home()
    assert complete.wait_for_path("inventory.html")
    assert complete.text(("css selector", "[data-test='title']")) == "Products"
