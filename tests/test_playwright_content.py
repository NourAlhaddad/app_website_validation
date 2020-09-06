"""Playwright content, image, metadata, and accessibility checks."""

from __future__ import annotations

import pytest


@pytest.mark.regression
@pytest.mark.playwright
def test_playwright_content_and_metadata(page, base_url):
    page.goto(base_url, wait_until="load", timeout=60_000)
    page.locator("h1").first.wait_for(state="attached", timeout=30_000)

    headline = page.locator("h1").first
    assert headline.is_visible()
    assert len(headline.inner_text().strip()) >= 10

    canonical = page.locator("link[rel=canonical]").first
    if canonical.count():
        assert canonical.get_attribute("href")

    images = page.locator("img")
    assert images.count() > 0
    broken_images = page.evaluate(
        """
        () => Array.from(document.images)
          .filter(img => img.complete && img.naturalWidth === 0)
          .map(img => img.src)
        """
    )
    assert not broken_images, "Broken images: {}".format(broken_images)


@pytest.mark.accessibility
@pytest.mark.playwright
def test_playwright_basic_accessibility(page, base_url):
    page.goto(base_url, wait_until="load", timeout=60_000)
    page.locator("h1").first.wait_for(state="attached", timeout=30_000)

    assert page.locator("h1").count() >= 1
    assert page.locator("main, [role=main]").count() >= 1
    duplicate_ids = page.evaluate(
        """
        () => {
          const ids = Array.from(document.querySelectorAll('[id]')).map(el => el.id);
          return ids.filter((id, index) => ids.indexOf(id) !== index);
        }
        """
    )
    assert not duplicate_ids, "Duplicate HTML ids: {}".format(sorted(set(duplicate_ids)))
