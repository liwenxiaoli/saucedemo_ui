"""练习 03：用页面对象串一遍完整下单流程（不用 pytest）。

和练习 01 一样是普通脚本，直接右键运行，能亲眼看着浏览器一步步走完：
    登录 → 商品页加购 → 购物车 → 填信息 → 确认金额 → 下单

重点体会一件事：**每一步的方法会返回"下一个页面的对象"**，
所以你不用自己管"现在在哪个页面"，跟着返回值往下写就行。

运行方式（PyCharm 终端，确认前面有 (.venv)）：
    python 练习/03_po_flow.py
"""
from selenium import webdriver

from pageobjects.login_page import LoginPage

driver = webdriver.Chrome()

# ---- 1. 登录 ----
# LoginPage 是登录页。login_as() 登录成功后，"把商品页交给你"（返回 ProductsPage）
login = LoginPage(driver).open()
products = login.login_as("standard_user", "secret_sauce")
print("1. 登录完成，当前地址:", products.url)
#   注意：products 已经是 ProductsPage 了，后面用它调商品页的方法

# ---- 2. 商品页：加两件商品 ----
products.add_to_cart("sauce-labs-backpack")
products.add_to_cart("sauce-labs-bike-light")
print("2. 加购后，购物车角标显示:", products.cart_count())

# ---- 3. 进购物车 ----
# go_cart() 点了购物车图标，然后返回 CartPage
cart = products.go_cart()
print("3. 购物车里的商品:", cart.item_names())

# ---- 4. 结算：填信息 → 看金额 ----
# checkout() 点了 Checkout 按钮，返回 CheckoutPage
checkout = cart.checkout()
checkout.fill_info("张", "三", "100000")
checkout.continue_to_overview()
print("4. 订单总金额:", checkout.total())

# ---- 5. 提交订单 ----
checkout.finish()
print("5. 页面提示:", checkout.complete_text())
#   这一行应该打印：Thank you for your order!

driver.quit()

# ============================================================
# 看完了想一想（答案在第 2 周指南里）：
#
# 1. 上面 5 步里，有没有一行 assert？
#    没有 —— 所以它只是"脚本"，还不是"测试"。断言要写在 testcases/ 里。
#
# 2. 如果 saucedemo 把"加入购物车"按钮的 id 改了，
#    你要改几个地方？
#    只改 products_page.py 里 add_btn() 一处。用例代码一个字都不用动 ——
#    这就是 PO 模式最大的好处。
#
# 3. 变量 products / cart / checkout 分别是什么类型？
#    ProductsPage / CartPage / CheckoutPage。
#    它们都继承自 BasePage，所以都能用 click / input_text / text 这些方法。
# ============================================================
