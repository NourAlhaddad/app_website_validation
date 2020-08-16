"""Basic responsive layout checks."""

import pytest

from pages.home_page import HomePage


@pytest.mark.regression
@pytest.mark.parametrize(
    ("width", "height"),
    [(1440, 900), (768, 1024), (390, 844)],
)
def test_responsive_header_and_main_content(driver, base_url, width, height):
    driver.set_window_size(width, height)
    homepage = HomePage(driver)
    homepage.open(base_url)

    assert homepage.header_displayed(), "Header missing at {}x{}".format(width, height)
    assert homepage.main_content_displayed(), "Main content missing at {}x{}".format(width, height)