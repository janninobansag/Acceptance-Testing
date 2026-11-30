"""Valid and missing customer information during checkout."""

import pytest

from utilities.helpers import checkout_information


@pytest.mark.regression
def test_TC_CHK_001_valid_information(driver):
    """Completed customer details should advance to order overview."""
    page = checkout_information(driver)
    page.submit("Alex", "Student", "12345")
    assert page.wait_for_path("checkout-step-two.html")
    assert page.text(("css selector", "[data-test='title']")) == "Checkout: Overview"


# These two cases deliberately leave one required field empty.
@pytest.mark.parametrize("first,last,postal,expected", [
    pytest.param("", "Student", "12345", "First Name is required", id="TC-CHK-002"),
    pytest.param("Alex", "Student", "", "Postal Code is required", id="TC-CHK-003"),
])
def test_required_information(driver, first, last, postal, expected):
    """The form should explain which required field is missing."""
    page = checkout_information(driver)
    page.submit(first, last, postal)
    assert expected.lower() in page.error_message().lower()
