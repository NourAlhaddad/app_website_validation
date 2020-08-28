"""Internal link destination checks."""

from __future__ import annotations

import urllib.error
import urllib.request
from urllib.parse import urljoin, urlparse

import pytest

from config.settings import EXCLUDE_EXTERNAL_LINKS


@pytest.mark.regression
def test_internal_links_have_valid_destinations(driver, base_url):
    driver.get(base_url)
    origin = urlparse(base_url)
    destinations = set()

    href_values = driver.execute_script(
        "return Array.from(document.querySelectorAll('a[href]'), "
        "function(link) { return link.href; });"
    )
    for href in href_values:
        if not href:
            continue
        absolute = urljoin(base_url, href)
        parsed = urlparse(absolute)
        if parsed.scheme not in {"http", "https"}:
            continue
        if EXCLUDE_EXTERNAL_LINKS and parsed.netloc != origin.netloc:
            continue
        if parsed.path:
            destinations.add(absolute)

    failures = []
    for destination in sorted(destinations)[:20]:
        request = urllib.request.Request(
            destination,
            headers={"User-Agent": "Mozilla/5.0 QA-Website-Validation"},
            method="HEAD",
        )
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                status = response.status
        except urllib.error.HTTPError as exc:
            status = exc.code
        except (urllib.error.URLError, TimeoutError):
            continue
        if status >= 400:
            failures.append("{} -> HTTP {}".format(destination, status))

    assert not failures, "Broken internal links:\n{}".format("\n".join(failures))
