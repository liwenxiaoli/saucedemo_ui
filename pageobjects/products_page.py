"""商品列表页（登录后落到这一页）。"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage


class ProductsPage(BasePage):
    TITLE = (By.XPATH, "//span[@data-test='title']")
    ITEM = (By.XPATH, "//div[@data-test='inventory-item']")
    ITEM_NAME = (By.XPATH, "//div[@data-test='inventory-item-name']")
    CART_BADGE = (By.XPATH, "//span[@data-test='shopping-cart-badge']")
    CART_LINK = (By.XPATH, "//a[@data-test='shopping-cart-link']")

    # ---- 动态定位：商品 id 拼进 id 属性 ----
    @staticmethod
    def add_btn(product_id):
        """product_id 形如 sauce-labs-backpack"""
        return (By.ID, f"add-to-cart-{product_id}")

    @staticmethod
    def remove_btn(product_id):
        return (By.ID, f"remove-{product_id}")

    # ---- 动作 ----
    def add_to_cart(self, product_id):
        self.click(self.add_btn(product_id))
        return self

    def add_to_cart_by_name(self, name):
        """按商品名加购。商品名比 id 更直观，推荐写用例时用它。"""
        locator = (
            By.XPATH,
            "//div[@data-test='inventory-item']"
            f"[.//div[@data-test='inventory-item-name' and normalize-space(text())='{name}']]"
            "//button",
        )
        return self.click(locator)

    def remove_from_cart(self, product_id):
        self.click(self.remove_btn(product_id))
        return self

    def cart_count(self):
        """购物车角标数字。角标在没有商品时不存在，所以会抛超时异常。"""
        return int(self.text(self.CART_BADGE))

    def item_names(self):
        return self.texts(self.ITEM_NAME)

    def go_cart(self):
        from pageobjects.cart_page import CartPage

        self.click(self.CART_LINK)
        return CartPage(self.driver)
