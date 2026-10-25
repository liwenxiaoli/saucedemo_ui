"""登录用例。

数据来自 data/users.yaml，用 parametrize 注入 ——
加一条登录用例只需要改 yaml，不用改代码。
"""
import allure
import pytest

from pageobjects.login_page import LoginPage
from utils.yaml_reader import load_yaml

CASES = load_yaml("users.yaml")["login_cases"]


@allure.feature("登录模块")
class TestLogin:
    @allure.story("不同账号的登录结果")
    @pytest.mark.smoke
    @pytest.mark.parametrize("case", CASES, ids=[c["case"] for c in CASES])
    def test_login(self, driver, case):
        page = LoginPage(driver).open()

        with allure.step(f"输入账号 {case['username']} 并登录"):
            page.login(case["username"], case["password"])

        if case["expect_success"]:
            with allure.step("断言：跳转到商品列表页"):
                assert page.wait_url_contains("inventory.html"), "登录后没有跳转到商品页"
            assert "inventory.html" in page.url
        else:
            with allure.step("断言：给出错误提示且停留在登录页"):
                error = page.error_message()
            assert case["error"] in error, f"实际提示: {error}"
            assert "inventory.html" not in page.url

    @allure.story("登录成功后商品列表可见")
    @pytest.mark.smoke
    def test_products_visible_after_login(self, driver):
        user = load_yaml("users.yaml")["valid_user"]
        page = LoginPage(driver).open().login_as(user["username"], user["password"])

        assert page.count(LoginPage.USERNAME) == 0, "登录后不应还停留在登录页"
        assert len(page.item_names()) == 6, "商品数量应为 6"
