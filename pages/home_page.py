from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    LOGO_LOCATORS = (
        (By.CSS_SELECTOR, ".c-logo--header"),
        (By.CSS_SELECTOR, ".l-header__logo"),
        (By.CSS_SELECTOR, "a.header__logo"),
        (By.CSS_SELECTOR, "header a[aria-label*='Home']"),
        (By.CSS_SELECTOR, "header img[alt]:not([alt=''])"),
    )
    HEADER_LOCATORS = (
        (By.CSS_SELECTOR, "header"),
        (By.CSS_SELECTOR, "[role='banner']"),
    )
    TOP_MENU_LOCATORS = (
        (By.CSS_SELECTOR, "nav.l-navbar__topics"),
        (By.CSS_SELECTOR, "nav.header__main-nav"),
        (By.CSS_SELECTOR, "header nav"),
        (By.CSS_SELECTOR, "nav[aria-label*='Main']"),
    )
    FOOTER_LOCATORS = (
        (By.CSS_SELECTOR, "footer.site-footer"),
        (By.CSS_SELECTOR, "footer"),
    )
    MAIN_LOCATORS = (
        (By.CSS_SELECTOR, "main"),
        (By.CSS_SELECTOR, "[role='main']"),
    )
    HEADLINE_LOCATORS = (
        (By.CSS_SELECTOR, "h1"),
        (By.CSS_SELECTOR, "main h1"),
    )

    def logo_displayed(self):
        return self.find_first(self.LOGO_LOCATORS) is not None

    def menu_displayed(self):
        return self.find_first(self.TOP_MENU_LOCATORS) is not None

    def footer_displayed(self):
        return self.find_first(self.FOOTER_LOCATORS) is not None

    def header_displayed(self):
        return self.find_first(self.HEADER_LOCATORS) is not None

    def main_content_displayed(self):
        element = self.find_first(self.MAIN_LOCATORS)
        return element is not None and element.is_displayed()

    def headline_text(self):
        element = self.find_first(self.HEADLINE_LOCATORS)
        return element.text.strip() if element else ""

    def navigation_links(self):
        nav = self.find_first(self.TOP_MENU_LOCATORS)
        if nav is None:
            return []
        return [
            (link.text.strip(), link.get_attribute("href"))
            for link in nav.find_elements(By.TAG_NAME, "a")
            if link.is_displayed()
        ]
