"""Compatibility exports for explicit Selenium waits."""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

__all__ = ["WebDriverWait", "EC"]
