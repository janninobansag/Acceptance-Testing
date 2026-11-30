"""Positive and negative checks for signing in to SauceDemo."""

import pytest

from config.config import LOCKED_USER, PASSWORD, STANDARD_USER
from pages.login_page import LoginPage


@pytest.mark.regression
def test_TC_LOGIN_001_valid_login(driver):
    """A valid account should reach the Products screen."""
    page = LoginPage(driver)
    page.open()
    page.login(STANDARD_USER, PASSWORD)
    assert page.wait_for_path("inventory.html")
    assert page.text(("css selector", "[data-test='title']")) == "Products"


# One function runs three separate invalid-login cases with different inputs.
@pytest.mark.parametrize("username,password,expected", [
    pytest.param("invalid_user", PASSWORD, "Username and password do not match", id="TC-LOGIN-002"),
    pytest.param("", PASSWORD, "Username is required", id="TC-LOGIN-003"),
    pytest.param(LOCKED_USER, PASSWORD, "locked out", id="TC-LOGIN-004"),
])
def test_login_rejected(driver, username, password, expected):
    """Rejected credentials should show their specific error message."""
    page = LoginPage(driver)
    page.open()
    page.login(username, password)
    assert expected.lower() in page.error_message().lower()
