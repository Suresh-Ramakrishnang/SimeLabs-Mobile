from datetime import datetime
from pathlib import Path

import pytest

from utils.driver_setup import create_driver


SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"
SCREENSHOTS_DIR.mkdir(exist_ok=True)


@pytest.fixture
def driver():
    mobile_driver = create_driver()
    try:
        yield mobile_driver
    finally:
        mobile_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or report.passed:
        return

    mobile_driver = item.funcargs.get("driver")
    if mobile_driver is None:
        return

    screenshot_name = f"{item.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    screenshot_path = SCREENSHOTS_DIR / screenshot_name
    mobile_driver.save_screenshot(str(screenshot_path))
