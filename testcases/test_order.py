"""下单流程用例。

一条正向端到端 + 两条异常场景，这是"完整项目"的最低配置：
只测成功路径的自动化，价值有限。
"""
import allure
import pytest

from utils.yaml_reader import load_yaml

DATA = load_yaml("users.yaml")
PRODUCTS = DATA["products"]
INFO = DATA["checkout_info"]


@allure.feature("下单流程")
class TestOrder:
    @allure.story("端到端：加购 → 购物车 → 结算 → 下单成功")
    @pytest.mark.e2e
    def test_e2e_order(self, products_page):
        with allure.step("加购两个商品"):
            for pid in PRODUCTS:
                products_page.add_to_cart(pid)

        with allure.step("断言：购物车角标显示 2"):
            assert products_page.cart_count() == len(PRODUCTS)

        with allure.step("进入购物车"):
            cart = products_page.go_cart()

        with allure.step("断言：购物车里有 2 件商品"):
            assert cart.item_count() == len(PRODUCTS)
            assert "Sauce Labs Backpack" in cart.item_names()

        with allure.step("填写收货信息并进入确认页"):
            checkout = cart.checkout()
            checkout.fill_info(INFO["first_name"], INFO["last_name"], INFO["postal_code"])
            checkout.continue_to_overview()

        with allure.step("断言：金额已计算出来"):
            assert "$" in checkout.total()
            assert "$" in checkout.subtotal()

        with allure.step("提交订单"):
            checkout.finish()

        with allure.step("断言：出现下单成功提示"):
            assert checkout.complete_text() == "Thank you for your order!"

    @allure.story("异常：收货信息不全时不能进入下一步")
    def test_checkout_missing_info(self, products_page):
        products_page.add_to_cart(PRODUCTS[0])
        checkout = products_page.go_cart().checkout()

        with allure.step("什么都不填直接点 Continue"):
            checkout.fill_info("", "", "")
            checkout.click_continue()

        with allure.step("断言：提示必填错误，且没有跳转"):
            error = checkout.error_message()
        assert "Error" in error
        assert "checkout-step-two" not in checkout.url

    @allure.story("购物车：加购后可以移除")
    def test_remove_from_cart(self, products_page):
        products_page.add_to_cart(PRODUCTS[0])

        with allure.step("断言：角标出现且为 1"):
            assert products_page.cart_count() == 1

        with allure.step("移除商品"):
            products_page.remove_from_cart(PRODUCTS[0])

        with allure.step("断言：角标消失"):
            assert not products_page.is_visible(
                products_page.CART_BADGE, timeout=3
            ), "移除后购物车角标应该消失"
