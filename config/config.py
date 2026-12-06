"""Shared site address, public demo accounts, waits, and expected prices."""

import os

BASE_URL = os.getenv("SAUCEDEMO_URL", "https://www.saucedemo.com/")  # Override for another test environment.
STANDARD_USER = "standard_user"
LOCKED_USER = "locked_out_user"
PASSWORD = "secret_sauce"  # Public demo credential.
WAIT_SECONDS = 10

# Known prices let the tests detect an unexpected product-price change.
PRODUCT_PRICES = {
    "Sauce Labs Backpack": 29.99,
    "Sauce Labs Bike Light": 9.99,
    "Sauce Labs Bolt T-Shirt": 15.99,
    "Sauce Labs Fleece Jacket": 49.99,
    "Sauce Labs Onesie": 7.99,
    "Test.allTheThings() T-Shirt (Red)": 15.99,
}
