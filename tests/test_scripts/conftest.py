import functools
import http.server
import os
import threading
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
from playwright.sync_api import Browser, Error, Page, sync_playwright
from sphinx.testing.util import SphinxTestApp

Open = Callable[[SphinxTestApp, str], Page]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, message_format: str, *args: object) -> None:
        """Keep the test output free of one line for each request."""


@pytest.fixture(scope="session")
def browser() -> Iterator[Browser]:
    """Start Chromium once, or skip the tests that need it where none starts."""
    with sync_playwright() as playwright:
        executable = os.environ.get("CHROMIUM_EXECUTABLE") or None
        try:
            started = playwright.chromium.launch(executable_path=executable)
        except Error as error:
            pytest.skip(f"No browser can start here: {error.message.splitlines()[0]}")
        yield started
        started.close()


@pytest.fixture
def open_page(browser: Browser) -> Iterator[Open]:
    """Build a site, serve its output over HTTP and open one of its pages."""
    servers: list[http.server.ThreadingHTTPServer] = []
    pages: list[Page] = []

    def opener(app: SphinxTestApp, name: str) -> Page:
        app.build()
        handler = functools.partial(QuietHandler, directory=str(Path(app.outdir)))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        servers.append(server)
        page = browser.new_page()
        pages.append(page)
        page.goto(f"http://127.0.0.1:{server.server_port}/{name}")
        return page

    yield opener
    for page in pages:
        page.close()
    for server in servers:
        server.shutdown()
        server.server_close()
