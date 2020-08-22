"""Smoke and homepage validation tests."""

import pytest

from pages.home_page import HomePage


@pytest.mark.smoke
@pytest.mark.sanity
def test_homepage_loads(driver, base_url, test_data):
    homepage = HomePage(driver)
    homepage.open(base_url)

    assert homepage.page_ready(), "Document did not reach readyState=complete"
    assert driver.current_url.startswith(("http://", "https://"))
    expected = test_data.get("globalnews", {}).get("expected_title_contains")
    if expected:
        assert expected.lower() in homepage.get_title().lower()


@pytest.mark.smoke
@pytest.mark.sanity
def test_homepage_elements(driver, base_url):
    homepage = HomePage(driver)
    homepage.open(base_url)

    assert homepage.logo_displayed(), "Main logo is not displayed"
    assert homepage.header_displayed(), "Page header is not displayed"
    assert homepage.menu_displayed(), "Top navigation is not displayed"
    assert homepage.main_content_displayed(), "Main content is not displayed"
    assert homepage.footer_displayed(), "Footer is not displayed"
