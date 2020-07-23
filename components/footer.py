"""Reusable footer component."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class FooterComponent(BasePage):
    LOCATORS = ((By.CSS_SELECTOR, "footer"), (By.CSS_SELECTOR, "[role='contentinfo']"))

    def is_visible(self) -> bool:
        return self.find_first(self.LOCATORS) is not None
