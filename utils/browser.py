"""Central Selenium WebDriver factory."""

from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from config.settings import BROWSER, HEADLESS, IMPLICIT_WAIT
from utils.logger import get_logger


logger = get_logger("browser")


def create_driver(
    browser: str = BROWSER,
    headless: bool = HEADLESS,
    window_width: int = 1920,
    window_height: int = 1080,
) -> webdriver.Remote:
    """Create and configure a Chrome or Firefox WebDriver instance."""

    browser = browser.strip().lower()

    if browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size={},{}".format(window_width, window_height))
        options.add_argument("--start-maximized")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        options.set_preference("dom.webdriver.enabled", False)
        driver = webdriver.Firefox(options=options)
        driver.set_window_size(window_width, window_height)
    else:
        raise ValueError("Unsupported browser {!r}. Use 'chrome' or 'firefox'.".format(browser))

    driver.implicitly_wait(IMPLICIT_WAIT)
    logger.info("Started %s WebDriver (headless=%s)", browser, headless)
    return driver


# Backwards-compatible alias for existing users.
get_driver = create_driver
