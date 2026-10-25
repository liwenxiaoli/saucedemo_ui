"""登录页。

saucedemo 的 base_url 就是登录页，所以 open() 不传参数即可。
"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage


class LoginPage(BasePage):
    # ---- 元素定位（约定：类属性全大写，命名以 _LOC 或直接用语义名）----
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR_MSG = (By.XPATH, "//h3[@data-test='error']")

    # ---- 页面动作 ----
    def login(self, username, password):
        """只负责"填 + 点"，不管成功失败。成功失败交给用例去断言。"""
        self.input_text(self.USERNAME, username)
        self.input_text(self.PASSWORD, password)
        return self.click(self.LOGIN_BTN)

    def login_as(self, username, password):
        """登录并等待跳转成功，返回商品页对象。失败会抛 TimeoutException。

        注意：页面对象之间的跳转在方法里返回下一个页面对象，
        这是 PO 模式里"页面流转"的常见写法。
        """
        from pageobjects.products_page import ProductsPage

        self.login(username, password)
        self.wait_url_contains("inventory.html")
        return ProductsPage(self.driver)

    def error_message(self):
        """读取登录失败时的红色提示条文本。"""
        return self.text(self.ERROR_MSG)
