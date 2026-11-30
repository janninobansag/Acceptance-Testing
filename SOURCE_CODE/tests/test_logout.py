"""Checks logout and access to a protected page afterward."""

import pytest

from pages.login_page import LoginPage
from utilities.helpers import login_standard


@pytest.mark.regression
def test_TC_OUT_001_logout_and_access_control(driver):
    """Logout should show login and block direct inventory access."""
    page = login_standard(driver)
    page.logout()
    login = LoginPage(driver)
    assert login.is_visible(login.USERNAME)
    page.open("inventory.html")
    assert "You can only access" in login.error_message()
