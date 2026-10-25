"""一键运行：跑测试 + 生成 Allure 报告 + 自动打开浏览器。

用法：python run.py
"""
import shutil
import subprocess
import sys
import webbrowser

from config.settings import ALLURE_DIR, REPORT_DIR


def main():
    subprocess.run([sys.executable, "-m", "pytest"], check=False)

    allure_cmd = shutil.which("allure")
    if not allure_cmd:
        print("\n未检测到 allure 命令。")
        print("安装后手动执行：allure serve reports/allure-results")
        return

    html_dir = REPORT_DIR / "allure-report"
    subprocess.run(
        [allure_cmd, "generate", str(ALLURE_DIR), "-o", str(html_dir), "--clean"],
        check=False,
    )
    webbrowser.open((html_dir / "index.html").as_uri())


if __name__ == "__main__":
    main()
