"""Ten checkout form cases, including required and boundary inputs."""

import pytest

from utilities.helpers import checkout_information


@pytest.mark.regression
def test_TC_CHK_001_valid_information(driver):
    """Complete customer information advances to overview."""
    page = checkout_information(driver)
    page.submit("Alex", "Student", "A1B2")
    assert page.wait_for_path("checkout-step-two.html")


@pytest.mark.parametrize("first,last,postal,expected", [
    pytest.param("", "Student", "12345", "First Name is required", id="TC-CHK-002"),
    pytest.param("Alex", "", "12345", "Last Name is required", id="TC-CHK-003"),
    pytest.param("Alex", "Student", "", "Postal Code is required", id="TC-CHK-004"),
    pytest.param("", "", "", "First Name is required", id="TC-CHK-005"),
])
def test_required_information(driver, first, last, postal, expected):
    """Each missing-field combination reports the required field."""
    page = checkout_information(driver)
    page.submit(first, last, postal)
    assert expected.lower() in page.error_message().lower()


def test_TC_CHK_006_numeric_postal_code(driver):
    """A numeric postal code is accepted."""
    page = checkout_information(driver)
    page.submit("Alex", "Student", "12345")
    assert page.wait_for_path("checkout-step-two.html")


def test_TC_CHK_007_cancel_information(driver):
    """Cancel on the information screen returns to the cart."""
    page = checkout_information(driver)
    page.cancel()
    assert page.wait_for_path("cart.html")
    assert page.text(("css selector", "[data-test='title']")) == "Your Cart"


def test_TC_CHK_008_one_character_fields(driver):
    """Minimum nonempty inputs are accepted by the demo form."""
    page = checkout_information(driver)
    page.submit("A", "B", "1")
    assert page.wait_for_path("checkout-step-two.html")


def test_TC_CHK_009_long_customer_input(driver):
    """Long nonempty customer input advances without truncating the flow."""
    page = checkout_information(driver)
    page.submit("A" * 64, "B" * 64, "9" * 64)
    assert page.wait_for_path("checkout-step-two.html")


def test_TC_CHK_010_unusual_postal_code(driver):
    """The demo form accepts a nonempty postal value with punctuation."""
    page = checkout_information(driver)
    page.submit("Alex", "Student", "A-1 #")
    assert page.wait_for_path("checkout-step-two.html")
