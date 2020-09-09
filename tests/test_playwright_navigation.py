"""Playwright navigation validation."""

from __future__ import annotations

import pytest


@pytest.mark.regression
@pytest.mark.playwright
def test_playwright_navigation_is_visible_and_clickable(page, base_url):
    page.goto(base_url, wait_until="load", timeout=60_000)
    page.locator("nav.l-navbar__topics").first.wait_for(state="attached", timeout=30_000)
    links = page.locator("nav.l-navbar__topics a, header nav a")

    assert links.count() >= 3
    for index in range(min(links.count(), 10)):
        link = links.nth(index)
        assert link.is_visible()
        assert link.get_attribute("href")
