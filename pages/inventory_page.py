"""Actions and product data on the inventory (Products) screen."""

from decimal import Decimal
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Use product-card locators so tests can work by product name."""
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    CARDS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    DESCRIPTIONS = (By.CSS_SELECTOR, "[data-test='inventory-item-desc']")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")

    def product_names(self):
        self.visible(self.CARDS)
        return [element.text for element in self.driver.find_elements(*self.NAMES)]

    def product_prices(self):
        self.visible(self.CARDS)
        return [Decimal(element.text.replace("$", "")) for element in self.driver.find_elements(*self.PRICES)]

    def descriptions(self):
        self.visible(self.CARDS)
        return [element.text for element in self.driver.find_elements(*self.DESCRIPTIONS)]

    def card(self, name):
        """Find the one product card whose displayed name matches `name`."""
        self.visible(self.CARDS)
        for card in self.driver.find_elements(*self.CARDS):
            if card.find_element(By.CSS_SELECTOR, "[data-test='inventory-item-name']").text == name:
                return card
        raise AssertionError(f"Product not found: {name}")

    def add(self, name):
        # A Remove button confirms the item was added to the cart.
        self.card(name).find_element(By.CSS_SELECTOR, "button[data-test^='add-to-cart']").click()
        self.wait.until(lambda _: self.card(name).find_elements(By.CSS_SELECTOR, "button[data-test^='remove']"))

    def remove(self, name):
        # An Add to cart button confirms the item was removed.
        self.card(name).find_element(By.CSS_SELECTOR, "button[data-test^='remove']").click()
        self.wait.until(lambda _: self.card(name).find_elements(By.CSS_SELECTOR, "button[data-test^='add-to-cart']"))

    def open_product(self, name):
        self.card(name).find_element(By.CSS_SELECTOR, "[data-test='inventory-item-name']").click()

    def sort_by(self, code):
        Select(self.visible(self.SORT)).select_by_value(code)

    def product_image_loaded(self, name):
        """Check that the image has a source and decoded visible pixels."""
        image = self.card(name).find_element(By.CSS_SELECTOR, "img")
        return bool(image.get_attribute("src")) and self.driver.execute_script(
            "return arguments[0].complete && arguments[0].naturalWidth > 0;", image
        )
