import pytest
from utils.browser import get_driver
from pages.home_page import HomePage
from config.settings import BASE_URL

@pytest.mark.sanity
def test_homepage_elements():
    driver = get_driver()
    driver.get(BASE_URL)

    homepage = HomePage(driver)

    assert homepage.logo_displayed(), "Logo not displayed"
    assert homepage.menu_displayed(), "Top menu not displayed"
    assert homepage.footer_displayed(), "Footer not displayed"

    driver.quit()
