"""Central application and test configuration."""

from __future__ import annotations

import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _env_bool(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _env_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


BASE_URL = os.getenv("BASE_URL", "https://globalnews.ca/")
BROWSER = os.getenv("BROWSER", "chrome").strip().lower()
HEADLESS = _env_bool("HEADLESS", False)
IMPLICIT_WAIT = _env_int("IMPLICIT_WAIT", 0)
EXPLICIT_WAIT = _env_int("EXPLICIT_WAIT", 15)
DEFAULT_TIMEOUT = _env_int("DEFAULT_TIMEOUT", 15)
SCREENSHOT_ON_FAILURE = _env_bool("SCREENSHOT_ON_FAILURE", True)
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
REPORT_PATH = PROJECT_ROOT / os.getenv("REPORT_PATH", "reports/report.html")
LOG_PATH = PROJECT_ROOT / os.getenv("LOG_PATH", "logs/test.log")
SCREENSHOT_DIR = PROJECT_ROOT / os.getenv("SCREENSHOT_DIR", "screenshots")
TEST_DATA_PATH = PROJECT_ROOT / os.getenv(
    "TEST_DATA_PATH", "test_data/test_data.json"
)
EXCLUDE_EXTERNAL_LINKS = _env_bool("EXCLUDE_EXTERNAL_LINKS", True)
PLAYWRIGHT_BROWSER = os.getenv("PLAYWRIGHT_BROWSER", "chromium").strip().lower()
PLAYWRIGHT_HEADLESS = _env_bool("PLAYWRIGHT_HEADLESS", True)
