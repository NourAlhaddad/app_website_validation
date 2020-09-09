"""Playwright homepage and website structure validation."""

from __future__ import annotations

import pytest


@pytest.mark.smoke
@pytest.mark.playwright
def test_playwright_homepage_loads(page, base_url, browser_name):
    response = page.goto(base_url, wait_until="load", timeout=60_000)

    assert response is not None
    assert response.status < 400
    assert page.url.startswith(("http://", "https://"))
    assert page.title().strip()

    page.locator("header, .l-header").first.wait_for(state="visible", timeout=30_000)
    assert page.locator("header, .l-header").first.is_visible()
    assert page.locator("main, [role=main]").first.is_visible()
    assert page.locator("footer").first.is_visible()
    assert len(page.locator("h1").all()) > 0
