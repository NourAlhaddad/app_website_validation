"""Footer validation tests."""

import pytest

from pages.home_page import HomePage


@pytest.mark.regression
def test_footer_is_visible(driver, base_url):
    homepage = HomePage(driver)
    homepage.open(base_url)

    assert homepage.footer_displayed(), "Footer was not found or is not visible"
