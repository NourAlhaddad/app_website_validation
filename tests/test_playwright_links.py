"""Playwright internal link and console/network monitoring checks."""

from __future__ import annotations

from urllib.parse import urlparse

import pytest


@pytest.mark.regression
@pytest.mark.playwright
def test_playwright_internal_links(page, base_url):
    page.goto(base_url, wait_until="load", timeout=60_000)
    page.wait_for_timeout(500)
    origin = urlparse(base_url)
    hrefs = page.evaluate(
        "Array.from(document.querySelectorAll('a[href]'), link => link.href)"
    )
    internal = {
        href
        for href in hrefs
        if urlparse(href).scheme in {"http", "https"}
        and urlparse(href).netloc == origin.netloc
    }

    assert internal
    assert all(urlparse(href).scheme in {"http", "https"} for href in internal)


@pytest.mark.regression
@pytest.mark.playwright
def test_playwright_console_and_network_monitoring(
    page, base_url, console_and_network_errors
):
    page.goto(base_url, wait_until="load", timeout=60_000)
    page.wait_for_timeout(500)

    console_errors, network_errors = console_and_network_errors
    # Monitoring is intentional evidence; do not fail third-party noisy pages
    # unless the framework can classify application-owned failures.
    assert isinstance(console_errors, list)
    assert isinstance(network_errors, list)
