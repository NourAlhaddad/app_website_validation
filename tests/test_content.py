"""Content validation tests."""

import pytest

from pages.home_page import HomePage


@pytest.mark.regression
def test_homepage_has_visible_headline(driver, base_url, test_data):
    homepage = HomePage(driver)
    homepage.open(base_url)
    headline = homepage.headline_text()
    minimum = test_data.get("globalnews", {}).get("minimum_headline_length", 10)

    assert len(headline) >= minimum, "Headline is empty or shorter than {} characters".format(minimum)
