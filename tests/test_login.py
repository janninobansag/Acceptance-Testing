"""Seven login cases from the assignment's authentication scenarios."""

import pytest

from config.config import LOCKED_USER, PASSWORD, STANDARD_USER
from pages.login_page import LoginPage


@pytest.mark.regression
def test_TC_LOGIN_001_valid_login(driver):
    """Correct public credentials open the inventory page."""
    page = LoginPage(driver)
    page.open()
    page.login(STANDARD_USER, PASSWORD)
    assert page.wait_for_path("inventory.html")
    assert page.text(("css selector", "[data-test='title']")) == "Products"


# Pytest creates one separate test result for every row below.
@pytest.mark.parametrize("username,password,expected", [
    pytest.param("invalid_user", PASSWORD, "Username and password do not match", id="TC-LOGIN-002"),
    pytest.param(STANDARD_USER, "wrong_password", "Username and password do not match", id="TC-LOGIN-003"),
    pytest.param("", PASSWORD, "Username is required", id="TC-LOGIN-004"),
    pytest.param(STANDARD_USER, "", "Password is required", id="TC-LOGIN-005"),
    pytest.param(LOCKED_USER, PASSWORD, "locked out", id="TC-LOGIN-006"),
    pytest.param("", "", "Username is required", id="TC-LOGIN-007"),
])
def test_login_rejected(driver, username, password, expected):
    """Each rejected input must show its own expected validation message."""
    page = LoginPage(driver)
    page.open()
    page.login(username, password)
    assert expected.lower() in page.error_message().lower()
