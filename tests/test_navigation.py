"""Navigation validation tests."""

import pytest

from pages.home_page import HomePage


@pytest.mark.regression
def test_navigation_links_are_visible_and_destinated(driver, base_url, test_data):
    homepage = HomePage(driver)
    homepage.open(base_url)
    links = homepage.navigation_links()
    minimum = test_data.get("globalnews", {}).get("minimum_navigation_links", 3)

    assert len(links) >= minimum, "Expected at least {} navigation links, found {}".format(minimum, len(links))
    for label, destination in links:
        assert label, "Navigation link has no visible text"
        assert destination and destination.startswith(("http://", "https://")), "Invalid destination: {}".format(destination)
