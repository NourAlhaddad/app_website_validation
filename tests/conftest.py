"""Shared pytest fixtures and command-line configuration."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterator

import pytest
from _pytest.nodes import Item
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import (
    BASE_URL,
    BROWSER,
    HEADLESS,
    SCREENSHOT_DIR,
    SCREENSHOT_ON_FAILURE,
    TEST_DATA_PATH,
)
from utils.browser import create_driver
from utils.logger import get_logger
from utils.screenshots import capture_screenshot


logger = get_logger("pytest")


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--engine",
        action="store",
        default="selenium",
        choices=["selenium", "playwright", "all"],
    )
    # Selenium uses this shared --browser option; chromium is mapped to Chrome.
    parser.addoption("--headless", action="store_true", default=None)


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "selenium: Tests using Selenium")
    config.addinivalue_line("markers", "playwright: Tests using Playwright")
    config.addinivalue_line("markers", "responsive: Responsive viewport tests")
    config.addinivalue_line("markers", "accessibility: Basic accessibility checks")
    config.addinivalue_line("markers", "browser_compatibility: Cross-browser checks")


def pytest_collection_modifyitems(
    config: pytest.Config, items: list[pytest.Item]
) -> None:
    engine = config.getoption("--engine")
    for item in items:
        is_playwright = "test_playwright_" in item.nodeid
        required_engine = "playwright" if is_playwright else "selenium"
        item.add_marker(pytest.mark.playwright if is_playwright else pytest.mark.selenium)
        if engine != "all" and required_engine != engine:
            item.add_marker(
                pytest.mark.skip(
                    reason="Excluded by --engine={}".format(engine)
                )
            )


@pytest.fixture(scope="session")
def test_data() -> dict:
    path = Path(TEST_DATA_PATH)
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture
def driver(request: pytest.FixtureRequest) -> Iterator[WebDriver]:
    selected_browsers = request.config.getoption("--browser") or []
    browser = selected_browsers[0] if selected_browsers else BROWSER
    if browser == "chromium":
        browser = "chrome"
    if browser == "webkit":
        raise pytest.UsageError("WebKit is only supported by the Playwright engine")
    headless_option = request.config.getoption("--headless")
    headless = HEADLESS if headless_option is None else headless_option

    web_driver = create_driver(browser=browser, headless=headless)
    logger.info("Fixture setup: browser=%s headless=%s", browser, headless)
    yield web_driver
    logger.info("Quitting WebDriver")
    web_driver.quit()


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture(scope="session")
def browser_type_launch_args(pytestconfig: pytest.Config) -> dict:
    """Use the shared --headless/HEADLESS settings for Playwright."""

    if pytestconfig.getoption("--headed"):
        headless = False
    else:
        headless_option = pytestconfig.getoption("--headless")
        headless = HEADLESS if headless_option is None else headless_option
    return {"headless": headless}


@pytest.fixture
def console_and_network_errors(page):
    console_errors = []
    network_errors = []

    page.on(
        "console",
        lambda message: console_errors.append(message.text)
        if message.type == "error"
        else None,
    )
    page.on(
        "requestfailed",
        lambda request: network_errors.append(
            "{}: {}".format(request.url, request.failure)
        ),
    )
    yield console_errors, network_errors


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: Item, call: pytest.CallInfo) -> Iterator[None]:
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or report.passed or not SCREENSHOT_ON_FAILURE:
        return

    web_driver = item.funcargs.get("driver")
    page = item.funcargs.get("page")
    screenshot = None
    if web_driver is not None:
        screenshot = capture_screenshot(web_driver, item.name)
    elif page is not None:
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        screenshot = SCREENSHOT_DIR / "pw_{}.png".format(
            item.name.replace("/", "_")
        )
        try:
            page.screenshot(path=str(screenshot), full_page=True)
        except Exception as exc:
            logger.warning("Could not capture Playwright screenshot: %s", exc)
            screenshot = None

    if screenshot:
        logger.error("Test failed: %s; screenshot=%s", item.name, screenshot)
        try:
            import pytest_html
            extras = pytest_html.extras
            html_plugin = item.config.pluginmanager.getplugin("html")
            if hasattr(report, "extra") and hasattr(extras, "image"):
                report.extra = getattr(report, "extra", []) + [extras.image(str(screenshot))]
        except Exception as exc:
            logger.warning("Could not attach screenshot to HTML report: %s", exc)
