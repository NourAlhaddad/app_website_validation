"""Reusable Selenium page operations."""

from __future__ import annotations

from typing import Iterable, Optional, Sequence

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import DEFAULT_TIMEOUT
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.driver = driver
        self.timeout = timeout
        self.logger = get_logger(self.__class__.__name__)

    def open(self, url: str) -> None:
        self.logger.info("Navigating to %s", url)
        self.driver.get(url)

    def wait_for_element(
        self, locator: tuple[str, str], timeout: Optional[int] = None
    ) -> WebElement:
        wait = WebDriverWait(
            self.driver, timeout or self.timeout
        )
        return wait.until(EC.presence_of_element_located(locator))

    def wait_for_visible(
        self, locator: tuple[str, str], timeout: Optional[int] = None
    ) -> WebElement:
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(
        self, locator: tuple[str, str], timeout: Optional[int] = None
    ) -> WebElement:
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    def find_all(self, locator: tuple[str, str]) -> list[WebElement]:
        return self.driver.find_elements(*locator)

    def find_first(
        self, locators: Iterable[tuple[str, str]]
    ) -> Optional[WebElement]:
        for locator in locators:
            elements = self.driver.find_elements(*locator)
            if elements:
                return elements[0]
        return None

    def click(
        self, locator: tuple[str, str], timeout: Optional[int] = None
    ) -> None:
        element = self.wait_for_clickable(locator, timeout)
        try:
            element.click()
        except StaleElementReferenceException:
            self.wait_for_clickable(locator, timeout).click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def get_text(self, locator: tuple[str, str]) -> str:
        return self.wait_for_visible(locator).text.strip()

    def is_displayed(
        self, locator: tuple[str, str], timeout: Optional[int] = None
    ) -> bool:
        try:
            return self.wait_for_visible(locator, timeout).is_displayed()
        except (TimeoutException, StaleElementReferenceException):
            return False

    def get_title(self) -> str:
        return self.driver.title.strip()

    def page_ready(self, timeout: Optional[int] = None) -> bool:
        wait = WebDriverWait(self.driver, timeout or self.timeout)
        try:
            return bool(wait.until(lambda driver: driver.execute_script(
                "return document.readyState"
            ) == "complete"))
        except TimeoutException:
            return False
