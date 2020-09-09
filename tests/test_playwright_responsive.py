"""Playwright responsive and mobile-emulation checks."""

from __future__ import annotations

import pytest


@pytest.mark.regression
@pytest.mark.responsive
@pytest.mark.playwright
@pytest.mark.parametrize(
    ("width", "height"),
    [(1440, 900), (768, 1024), (390, 844)],
)
def test_playwright_responsive_layout(browser, base_url, width, height):
    context = browser.new_context(
        viewport={"width": width, "height": height},
        user_agent=(
            "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 "
            "Chrome/120 Mobile Safari/537.36"
        )
        if width < 500
        else None,
    )
    page = context.new_page()
    try:
        page.goto(base_url, wait_until="load", timeout=60_000)
        header = page.locator("header, .l-header").first
        header.wait_for(state="visible", timeout=15_000)
        assert header.is_visible()
        assert page.locator("main, [role=main]").first.is_visible()
    finally:
        context.close()
