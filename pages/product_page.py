"""Details for one selected product."""

from decimal import Decimal
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    """Read a product's description and price or return to Products."""
    NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    DESCRIPTION = (By.CSS_SELECTOR, "[data-test='inventory-item-desc']")
    PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    BACK = (By.ID, "back-to-products")

    def price(self):
        return Decimal(self.text(self.PRICE).replace("$", ""))

    def back_to_products(self):
        self.click(self.BACK)
