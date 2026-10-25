"""结算流程（第一步填信息 → 第二步确认金额 → 完成页）。

三个页面属于同一条业务流程，放在一个类里比拆三个更好用。
URL 分别是：
    checkout-step-one.html   填收货信息
    checkout-step-two.html   确认订单金额
    checkout-complete.html   下单成功
"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage


class CheckoutPage(BasePage):
    # 第一步：收货信息
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    ERROR_MSG = (By.XPATH, "//h3[@data-test='error']")

    # 第二步：金额
    SUBTOTAL = (By.XPATH, "//div[@data-test='subtotal-label']")
    TAX = (By.XPATH, "//div[@data-test='tax-label']")
    TOTAL = (By.XPATH, "//div[@data-test='total-label']")
    FINISH_BTN = (By.ID, "finish")

    # 完成页
    COMPLETE_HEADER = (By.XPATH, "//h2[@data-test='complete-header']")

    def fill_info(self, first_name, last_name, postal_code):
        self.input_text(self.FIRST_NAME, first_name)
        self.input_text(self.LAST_NAME, last_name)
        self.input_text(self.POSTAL_CODE, postal_code)
        return self

    def click_continue(self):
        """点 Continue，但不假设一定成功 —— 缺信息时页面不跳转。"""
        return self.click(self.CONTINUE_BTN)

    def continue_to_overview(self):
        """点 Continue 并等待进入第二步。"""
        self.click(self.CONTINUE_BTN)
        self.wait_url_contains("checkout-step-two.html")
        return self

    def subtotal(self):
        return self.text(self.SUBTOTAL)

    def total(self):
        return self.text(self.TOTAL)

    def finish(self):
        self.click(self.FINISH_BTN)
        self.wait_url_contains("checkout-complete.html")
        return self

    def complete_text(self):
        return self.text(self.COMPLETE_HEADER)

    def error_message(self):
        return self.text(self.ERROR_MSG)
