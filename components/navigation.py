"""Reusable navigation component."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class NavigationComponent(BasePage):
    LOCATORS = (
        (By.CSS_SELECTOR, "header nav"),
        (By.CSS_SELECTOR, "nav[aria-label*='Main']"),
        (By.CSS_SELECTOR, "nav"),
    )

    def links(self) -> list[tuple[str, str]]:
        nav = self.find_first(self.LOCATORS)
        if nav is None:
            return []
        return [
            (link.text.strip(), link.get_attribute("href"))
            for link in nav.find_elements(By.TAG_NAME, "a")
            if link.is_displayed()
        ]
