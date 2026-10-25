# saucedemo UI 自动化测试

基于 **pytest + Selenium 4 + Allure** 的 Web 自动化测试练习项目，被测站点是
<https://www.saucedemo.com>（一个专为自动化练习设计的电商 Demo）。

## 一、环境准备

```bash
# 1. 建虚拟环境（推荐）
python -m venv .venv
.venv\Scripts\activate        # Windows

# 2. 装依赖
pip install -r requirements.txt
```

> Selenium 4.6+ 自带 Selenium Manager，会自动下载匹配的浏览器驱动，
> **不需要手动下载 chromedriver**。只要装了 Chrome 就行。

Allure 命令行（可选，用来看报告）：

```bash
# 装了 scoop 的话
scoop install allure
# 或者去 https://github.com/allure-framework/allure2/releases 下 zip 配 PATH
```

## 二、怎么跑

```bash
# 跑全部用例
pytest

# 只跑冒烟
pytest -m smoke

# 本地调试，想看到浏览器界面：改 config/config.yaml 里 headless: false
pytest -m e2e

# 一键跑完并生成报告
python run.py
```

看 Allure 报告：

```bash
allure serve reports/allure-results
```

## 三、目录说明

```
saucedemo_ui/
├─ config/
│   ├─ config.yaml        # 站点地址、浏览器、超时等配置
│   └─ settings.py        # 读取配置 + 统一路径（不要用 os.getcwd()）
├─ base/
│   └─ base_page.py       # 页面基类：显式等待、点击、输入、截图
├─ pageobjects/
│   ├─ login_page.py      # 登录页
│   ├─ products_page.py   # 商品列表页
│   ├─ cart_page.py       # 购物车页
│   └─ checkout_page.py   # 结算流程（三步）
├─ testcases/
│   ├─ test_login.py      # 登录用例（yaml 数据驱动）
│   └─ test_order.py      # 下单用例（端到端 + 异常）
├─ data/
│   └─ users.yaml         # 账号、商品、收货信息
├─ utils/
│   ├─ logger.py          # 日志
│   └─ yaml_reader.py     # 读 yaml
├─ conftest.py            # driver fixture + 失败自动截图
├─ pytest.ini             # pytest 配置
└─ run.py                 # 一键执行
```

## 四、账号

所有用户密码统一是 `secret_sauce`：

| 用户名 | 说明 |
| --- | --- |
| `standard_user` | 正常用户，主流程用这个 |
| `locked_out_user` | 被锁定，用来测登录失败 |
| `problem_user` | 页面有缺陷，练异常定位 |
| `performance_glitch_user` | 响应慢，专门用来验证显式等待 |

## 五、这个项目的几条硬规矩

1. **代码里不允许出现 `time.sleep()`**，全部用 `WebDriverWait`
2. **页面对象里不允许写 `assert`**，断言只在 `testcases/` 里
3. **隐式等待 `implicitly_wait` 保持 0**，只显式等待，避免等待时间叠加
4. **账号、商品名、金额阈值不写死在代码里**，放 `data/`
5. 每条用例必须有真实断言，不允许只 `print`

详细的三周学习计划见 `docs/阶段一-学习指南.md`。
