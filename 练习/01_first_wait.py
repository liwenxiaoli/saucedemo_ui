"""练习 01：亲手用一次显式等待。

这是整个自动化里最核心的一个知识点。
运行方式：在 PyCharm 终端里（确认前面有 (.venv)）输入
    python 练习/01_first_wait.py

运行时会弹出 Chrome 窗口，打开 saucedemo，
等输入框出现后自动填入账号 —— 你亲眼看看"等元素出现"是什么感觉。
"""

# 1. 先导入需要的工具（这三行是固定搭配，写 UI 自动化每次都要）
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 2. 打开一个 Chrome 浏览器，driver 就代表"这个浏览器"，后面都通过它操作
driver = webdriver.Chrome()

# 3. 让浏览器访问 saucedemo
driver.get("https://www.saucedemo.com")
#    打印一下网页标题：能看到 "Swag Labs" 就说明网页真的打开成功了
print("网页标题:", driver.title)

# 4. 核心：显式等待
#    locator = (By.ID, "user-name")
#    含义拆开看：By.ID 表示"按 id 找"，"user-name" 是要找的那个 id
#    合起来 = 「按 id 找到 user-name 这个输入框」
#    就像找人：方式（按工牌号）+ 编号（A1024）
locator = (By.ID, "user-name")
password = (By.ID, "password")
deng= (By.ID, "login-button")
#    WebDriverWait(driver, 10) 建一个"等待器"，绑定这个浏览器，最多等 10 秒
#    .until(条件) 每 0.5 秒问一次浏览器：条件满足了吗？
#    满足 → 立刻返回这个元素；10 秒还没满足 → 抛 TimeoutException 报错
#    EC.visibility_of_element_located(locator) 就是那个"条件"：
#    「这个元素存在，而且看得见」
box = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located(locator)
)

# 5. 拿到元素之后才能操作它：往里面输入账号
box.send_keys("standard_user")
print("输入成功 —— 这一行能打印出来说明元素真的找到了")

pwd = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located(password)
)
pwd.send_keys("secret_sauce")

login_btn= WebDriverWait(driver, 10).until(

    EC.element_to_be_clickable(deng)
)
login_btn.click()

WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))
print("登录成功，跳到了商品页")

# 6. 收尾：关掉浏览器。不关的话 Chrome 进程会一直留着
driver.quit()

# ============================================================
# 练习 2（看报错长什么样）：把上面第 30 行改成
#     locator = (By.ID, "user-name-不存在的")
# 再跑一次，你会看到 TimeoutException —— 一堆 chromedriver! 开头的
# 英文不用管，只看最后一行：selenium.common.exceptions.TimeoutException
# 意思就是「等了 10 秒，这个元素始终没出现」。
# 看完记得改回 "user-name"。
# ============================================================
# 练习 3（自己写，别复制）：在上面第 5 步后面接着加 4 行，完成登录
#     密码框 id = password
#     登录按钮 id = login-button
#     判断是否登录成功（网址变成 inventory.html）：
#         WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))
#     全部账号的密码统一是：secret_sauce
# ============================================================
