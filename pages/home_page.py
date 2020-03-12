from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    # Locators
    LOGO = (By.CSS_SELECTOR, "a.header__logo")
    TOP_MENU = (By.CSS_SELECTOR, "nav.header__main-nav")
    FOOTER = (By.CSS_SELECTOR, "footer.site-footer")

    def logo_displayed(self):
        return self.is_displayed(self.LOGO)

    def menu_displayed(self):
        return self.is_displayed(self.TOP_MENU)

    def footer_displayed(self):
        return self.is_displayed(self.FOOTER)
