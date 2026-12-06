"""Actions and item details on the shopping cart screen."""

from decimal import Decimal
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """Read cart items and move to the next shopping step."""
    TITLE = (By.XPATH, "//span[@data-test='title']")
    ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    CONTINUE = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def items(self):
        # The URL may change before the Cart screen finishes rendering.
        self.wait.until(lambda _: self.text(self.TITLE) == "Your Cart")
        return self.driver.find_elements(*self.ITEMS)

    def names(self):
        return [item.find_element(By.CSS_SELECTOR, "[data-test='inventory-item-name']").text for item in self.items()]

    def _item(self, name):
        for item in self.items():
            if item.find_element(By.CSS_SELECTOR, "[data-test='inventory-item-name']").text == name:
                return item
        raise AssertionError(f"Cart item not found: {name}")

    def price_of(self, name):
        return Decimal(self._item(name).find_element(By.CSS_SELECTOR, "[data-test='inventory-item-price']").text.replace("$", ""))

    def quantity_of(self, name):
        return int(self._item(name).find_element(By.CSS_SELECTOR, "[data-test='item-quantity']").text)

    def remove(self, name):
        self._item(name).find_element(By.CSS_SELECTOR, "button[data-test^='remove']").click()
        self.wait.until(lambda _: name not in self.names())

    def continue_shopping(self):
        self.click(self.CONTINUE)

    def checkout(self):
        self.click(self.CHECKOUT)
