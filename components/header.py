"""Reusable header component."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HeaderComponent(BasePage):
    LOCATORS = ((By.CSS_SELECTOR, "header"), (By.CSS_SELECTOR, "[role='banner']"))

    def is_visible(self) -> bool:
        return self.find_first(self.LOCATORS) is not None
