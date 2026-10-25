"""购物车页。"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM = (By.XPATH, "//div[@data-test='inventory-item']")
    ITEM_NAME = (By.XPATH, "//div[@data-test='inventory-item-name']")
    CHECKOUT_BTN = (By.ID, "checkout")
    CONTINUE_SHOPPING_BTN = (By.ID, "continue-shopping")

    def item_count(self):
        return self.count(self.CART_ITEM)

    def item_names(self):
        return self.texts(self.ITEM_NAME)

    def checkout(self):
        from pageobjects.checkout_page import CheckoutPage

        self.click(self.CHECKOUT_BTN)
        return CheckoutPage(self.driver)
