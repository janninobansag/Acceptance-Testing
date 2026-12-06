"""Actions and fields on the SauceDemo login screen."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Find login controls and read validation errors."""
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def login(self, username, password):
        self.visible(self.USERNAME).send_keys(username)
        self.visible(self.PASSWORD).send_keys(password)
        self.click(self.LOGIN_BUTTON)

    def error_message(self):
        return self.text(self.ERROR)
