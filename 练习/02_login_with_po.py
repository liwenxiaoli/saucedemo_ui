from selenium import webdriver
from pageobjects.login_page import LoginPage

driver = webdriver.Chrome()
page = LoginPage(driver).open()
page.login("standard_user", "secret_sauce")
print("登录后地址:", page.url)      # 应该是 .../inventory.html
driver.quit()
