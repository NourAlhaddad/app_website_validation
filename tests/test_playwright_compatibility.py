"""Playwright browser compatibility checks."""

from __future__ import annotations

import pytest


@pytest.mark.browser_compatibility
@pytest.mark.playwright
def test_playwright_browser_compatibility(page, base_url, browser_name):
    response = page.goto(base_url, wait_until="load", timeout=60_000)

    assert browser_name in {"chromium", "firefox", "webkit"}
    assert response is not None
    assert response.status < 400
    page.locator("header, .l-header").first.wait_for(state="visible", timeout=30_000)
    assert page.locator("header, .l-header").first.is_visible()
