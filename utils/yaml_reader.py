"""yaml 数据读取。

用例数据放在 data/ 下，代码里不写死账号密码。
"""
from config.settings import DATA_DIR
import yaml


def load_yaml(filename):
    """读 data/ 目录下的 yaml 文件，返回 dict。"""
    path = DATA_DIR / filename
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)
