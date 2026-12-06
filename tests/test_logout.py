"""Logout and access-control cases in the order completion module."""

import pytest

from pages.login_page import LoginPage
from utilities.helpers import login_standard


@pytest.mark.regression
def test_TC_ORD_004_logout(driver):
    """Logout returns the browser to the login form."""
    page = login_standard(driver)
    page.logout()
    login = LoginPage(driver)
    assert login.is_visible(login.USERNAME)
    assert login.is_visible(login.LOGIN_BUTTON)


def test_TC_ORD_005_inventory_access_after_logout(driver):
    """A direct inventory URL is denied after logout."""
    page = login_standard(driver)
    page.logout()
    page.open("inventory.html")
    login = LoginPage(driver)
    assert "You can only access" in login.error_message()
