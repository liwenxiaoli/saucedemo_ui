"""全局配置与路径。

为什么单独抽一个 settings.py？
- 路径统一用 Path(__file__) 推导，项目搬到任何目录都不会崩
  （不要用 os.getcwd()，也不要用 split("common")[0] 那种脆弱写法）
- 所有模块从这里取配置，改 yaml 就能换环境，不用改代码
"""
from pathlib import Path

import yaml

# ---- 目录 ----
ROOT_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = ROOT_DIR / "config" / "config.yaml"
DATA_DIR = ROOT_DIR / "data"
REPORT_DIR = ROOT_DIR / "reports"
SCREENSHOT_DIR = REPORT_DIR / "screenshots"
ALLURE_DIR = REPORT_DIR / "allure-results"
LOG_DIR = ROOT_DIR / "logs"


def load_config():
    with open(CONFIG_FILE, encoding="utf-8") as f:
        return yaml.safe_load(f)


CONFIG = load_config()

BASE_URL = CONFIG["base_url"]
BROWSER = CONFIG.get("browser", "chrome")
HEADLESS = CONFIG.get("headless", False)
TIMEOUT = CONFIG.get("timeout", 10)

# 跑之前先把目录建好，避免第一次运行时报目录不存在
for _d in (REPORT_DIR, SCREENSHOT_DIR, ALLURE_DIR, LOG_DIR):
    _d.mkdir(parents=True, exist_ok=True)
