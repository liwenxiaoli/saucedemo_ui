"""页面基类 —— 整个框架最重要的一层。

职责边界（PO 模式的核心规矩）：
    ✅ 这里放：等待、点击、输入、取文本、截图这些"通用动作"
    ❌ 这里不放：断言（assert）、业务流程、具体页面的元素定位

为什么坚决不用 time.sleep()？
    sleep(3) 的意思是"不管页面好了没好，我都等 3 秒"：
    - 页面 0.5 秒就准备好了 → 白等 2.5 秒，几百条用例累积下来非常慢
    - 页面 5 秒才好 → 3 秒不够，用例还是失败，而且失败原因很难查
    显式等待 WebDriverWait 是"最多等 N 秒，元素一出现立刻往下走"，
    又快又稳，这是面试几乎必问的点。
"""
import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import BASE_URL, SCREENSHOT_DIR, TIMEOUT
from utils.logger import logger


class BasePage:
    """所有页面对象的父类。页面类只负责描述"这个页面能干什么"。"""

    def __init__(self, driver, timeout=None):
        self.driver = driver
        self.timeout = timeout or TIMEOUT

    # ------------------------------------------------------------------
    # 等待：显式等待，全部带超时，没有任何 sleep
    # ------------------------------------------------------------------
    def wait_visible(self, locator, timeout=None):
        """等元素可见（存在 + 已渲染）。取文本、输入内容用它。"""
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_clickable(self, locator, timeout=None):
        """等元素可点击（可见 + 可交互）。点按钮用它，比 visible 更严格。"""
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_present(self, locator, timeout=None):
        """等元素出现在 DOM 里（不要求可见）。只要拿元素不想管可见性时用。"""
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.presence_of_element_located(locator)
        )

    def wait_url_contains(self, text, timeout=None):
        """等 URL 包含某个字符串。判断页面跳转最稳的方式。"""
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.url_contains(text)
        )

    # ------------------------------------------------------------------
    # 操作
    # ------------------------------------------------------------------
    def open(self, url=""):
        """打开页面，不传 url 就打开首页。返回 self 方便链式调用。"""
        target = url or BASE_URL
        logger.info("打开页面: %s", target)
        self.driver.get(target)
        return self

    def click(self, locator):
        self.wait_clickable(locator).click()
        logger.info("点击: %s", locator)
        return self

    def input_text(self, locator, value):
        element = self.wait_visible(locator)
        element.clear()
        element.send_keys(str(value))
        logger.info("输入 %s -> %s", locator, value)
        return self

    def text(self, locator):
        """取单个元素的文本。"""
        return self.wait_visible(locator).text

    def texts(self, locator):
        """取一组元素的文本，返回 list。"""
        elements = WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_all_elements_located(locator)
        )
        return [e.text for e in elements]

    def count(self, locator):
        """数元素个数。"""
        return len(self.driver.find_elements(*locator))

    def is_visible(self, locator, timeout=3):
        """判断元素是否在短时间内出现。用来做"元素应该消失"这类反向断言。"""
        try:
            self.wait_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    # ------------------------------------------------------------------
    # 辅助
    # ------------------------------------------------------------------
    def screenshot(self, name="page"):
        """截图存到 reports/screenshots/，返回文件路径。"""
        path = SCREENSHOT_DIR / f"{name}_{time.strftime('%H%M%S')}.png"
        self.driver.save_screenshot(str(path))
        logger.info("截图保存: %s", path)
        return str(path)

    @property
    def title(self):
        return self.driver.title

    @property
    def url(self):
        return self.driver.current_url
