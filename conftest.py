"""pytest 全局配置。

这里做三件事：
1. driver fixture —— 每条用例开一个干净的浏览器，跑完自动关
2. 用例失败自动截图，并附到 Allure 报告里
3. 提供 login_page / products_page 之类的快捷 fixture
"""
import time

import allure
import pytest
from selenium import webdriver

from config.settings import BROWSER, HEADLESS, SCREENSHOT_DIR
from pageobjects.login_page import LoginPage
from pageobjects.products_page import ProductsPage
from utils.logger import logger
from utils.yaml_reader import load_yaml


def create_driver():
    """按配置创建浏览器。Selenium 4 自带 Selenium Manager，不用手动下载驱动。"""
    if BROWSER == "chrome":
        options = webdriver.ChromeOptions()
        if HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,900")
        return webdriver.Chrome(options=options)

    if BROWSER == "edge":
        options = webdriver.EdgeOptions()
        if HEADLESS:
            options.add_argument("--headless=new")
        return webdriver.Edge(options=options)

    if BROWSER == "firefox":
        options = webdriver.FirefoxOptions()
        if HEADLESS:
            options.add_argument("-headless")
        return webdriver.Firefox(options=options)

    raise ValueError(f"不支持的浏览器: {BROWSER}")


@pytest.fixture(scope="function")
def driver():
    """function 级：每条用例一个全新浏览器，用例之间互不污染。

    注意 implicit_wait 保持默认 0。
    隐式等待 + 显式等待混用会产生"等待时间叠加"的诡异问题，新手很容易踩。
    """
    _driver = create_driver()
    logger.info("浏览器启动")
    yield _driver
    _driver.quit()
    logger.info("浏览器关闭")


@pytest.fixture
def login_page(driver):
    """已打开登录页的 LoginPage 对象。"""
    return LoginPage(driver).open()


@pytest.fixture
def products_page(driver):
    """已登录、停留在商品列表页的 ProductsPage 对象。

    把"登录"这个前置条件放进 fixture，业务用例里就只写业务，
    不用每条用例都重复登录一遍。
    """
    user = load_yaml("users.yaml")["valid_user"]
    return LoginPage(driver).open().login_as(user["username"], user["password"])


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """用例失败时自动截图，塞进 Allure 报告。

    这是排查 UI 自动化失败最重要的手段 ——
    光看报错你永远不知道失败那一刻页面上是什么。
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        _driver = item.funcargs.get("driver")
        if _driver is None:
            return
        path = SCREENSHOT_DIR / f"{item.name}_{time.strftime('%H%M%S')}.png"
        try:
            _driver.save_screenshot(str(path))
            allure.attach.file(
                str(path),
                name="失败截图",
                attachment_type=allure.attachment_type.PNG,
            )
            logger.error("用例失败，截图: %s", path)
        except Exception as exc:  # 浏览器已经崩掉时截图会失败，不能让它掩盖真正的错误
            logger.warning("截图失败: %s", exc)
