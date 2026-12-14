import functools
import http.server
import os
import subprocess
import sys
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


def install_chromium() -> None:
    """Install the headless Chromium Playwright drives, once for the session."""
    subprocess.run(
        [sys.executable, "-m", "playwright", "install", "chromium-headless-shell"],
        check=True,
    )


@pytest.fixture(scope="session")
def browser() -> Iterator[Browser]:
    """Start Chromium once.

    Under ``CI`` a browser that cannot start is installed once and started
    again, and one that still cannot start fails the session. Elsewhere the
    tests that need a browser are skipped.
    """
    in_ci = bool(os.environ.get("CI"))
    executable = os.environ.get("CHROMIUM_EXECUTABLE") or None
    with sync_playwright() as playwright:
        try:
            started = playwright.chromium.launch(executable_path=executable)
        except Error as error:
            if not in_ci:
                pytest.skip(
                    f"No browser can start here: {error.message.splitlines()[0]}"
                )
            install_chromium()
            started = playwright.chromium.launch(executable_path=executable)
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
