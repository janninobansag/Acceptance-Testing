"""Confirmation screen shown after an order is finished."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CompletePage(BasePage):
    """Read the success message and return to the product list."""
    HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")
    MESSAGE = (By.CSS_SELECTOR, "[data-test='complete-text']")
    BACK_HOME = (By.ID, "back-to-products")

    def back_home(self):
        self.click(self.BACK_HOME)
