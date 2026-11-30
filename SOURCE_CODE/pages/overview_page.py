"""Read order amounts and actions on the checkout overview screen."""

from decimal import Decimal
import re
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OverviewPage(BasePage):
    """Check the items, totals, and final checkout buttons."""
    NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    QUANTITIES = (By.CSS_SELECTOR, "[data-test='item-quantity']")
    SUBTOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL = (By.CSS_SELECTOR, "[data-test='total-label']")
    FINISH = (By.ID, "finish")
    CANCEL = (By.ID, "cancel")

    def names(self):
        return [element.text for element in self.driver.find_elements(*self.NAMES)]

    def quantities(self):
        return [int(element.text) for element in self.driver.find_elements(*self.QUANTITIES)]

    def amount(self, locator):
        # The label includes words such as "Tax:"; extract only the dollar amount.
        match = re.search(r"\$(\d+\.\d{2})", self.text(locator))
        assert match, f"No currency amount in {locator}"
        return Decimal(match.group(1))

    def finish(self):
        self.click(self.FINISH)

    def cancel(self):
        self.click(self.CANCEL)
