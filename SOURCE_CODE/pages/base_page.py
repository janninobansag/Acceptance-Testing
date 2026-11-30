"""Browser actions and waits shared by every SauceDemo page class."""

from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import BASE_URL, WAIT_SECONDS


class BasePage:
    """Keep common locators and actions in one place for reuse."""
    MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS, ignored_exceptions=(StaleElementReferenceException,))

    def open(self, path=""):
        self.driver.get(BASE_URL.rstrip("/") + "/" + path.lstrip("/"))

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        self.clickable(locator).click()

    def text(self, locator):
        """Read visible text, retrying if the page replaces an element."""
        def read_visible_text(driver):
            element = driver.find_element(*locator)
            if not element.is_displayed():
                return False
            value = element.text
            return value if value.strip() else False

        return WebDriverWait(
            self.driver,
            WAIT_SECONDS,
            ignored_exceptions=(StaleElementReferenceException,),
        ).until(read_visible_text)

    def is_visible(self, locator):
        try:
            return self.visible(locator).is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False

    def wait_for_path(self, path):
        self.wait.until(EC.url_contains(path))
        return path in self.driver.current_url

    def cart_count(self):
        """Return zero when the cart badge is absent, as it is for an empty cart."""
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def wait_for_cart_count(self, expected):
        return self.wait.until(lambda _: self.cart_count() == expected)

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU)
        self.click(self.LOGOUT)

    def go_back(self):
        self.driver.back()

    def refresh(self):
        self.driver.refresh()
