"""Failure screenshot utilities."""

from __future__ import annotations

import re
from pathlib import Path

from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import SCREENSHOT_DIR
from utils.logger import get_logger


logger = get_logger("screenshots")


def capture_screenshot(driver: WebDriver, test_name: str) -> Path:
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", test_name)
    path = SCREENSHOT_DIR / "{}.png".format(safe_name)
    try:
        driver.save_screenshot(str(path))
        logger.info("Saved screenshot to %s", path)
    except Exception as exc:
        logger.error("Could not capture screenshot: %s", exc)
    return path
