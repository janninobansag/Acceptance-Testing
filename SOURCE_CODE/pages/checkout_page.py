"""Customer information form used during checkout."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Enter customer details and read required-field errors."""
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    CANCEL = (By.ID, "cancel")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def submit(self, first_name, last_name, postal_code):
        self.visible(self.FIRST_NAME).send_keys(first_name)
        self.visible(self.LAST_NAME).send_keys(last_name)
        self.visible(self.POSTAL_CODE).send_keys(postal_code)
        self.click(self.CONTINUE)

    def error_message(self):
        return self.text(self.ERROR)

    def cancel(self):
        self.click(self.CANCEL)
