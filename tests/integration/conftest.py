"""
Fixtures for the integration suite.

These tests exercise the framework's real Page Objects (pages/*.py) and
BasePage against an actual Chromium browser, driven through Playwright's
synchronous API exactly as the BDD suite does. Instead of the live
SauceDemo site (which these tests must not depend on), they point at a
small local, static HTML replica under tests/integration/mock_site that
reproduces the same data-test attributes and page flow. The replica is
served by an in-process HTTP server on 127.0.0.1 so no outbound network
access or extra processes are required.
"""
import functools
import http.server
import threading
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

MOCK_SITE = Path(__file__).parent / "mock_site"


@pytest.fixture(scope="session")
def mock_server():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(MOCK_SITE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    port = server.server_address[1]
    try:
        yield f"http://127.0.0.1:{port}"
    finally:
        server.shutdown()
        thread.join(timeout=5)


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as playwright:
        chromium = playwright.chromium.launch(headless=True)
        try:
            yield chromium
        finally:
            chromium.close()


@pytest.fixture()
def page(browser):
    context = browser.new_context(viewport={"width": 1280, "height": 800})
    pg = context.new_page()
    try:
        yield pg
    finally:
        context.close()
