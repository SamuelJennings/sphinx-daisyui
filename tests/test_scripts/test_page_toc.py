import pytest
from playwright.sync_api import Page
from sphinx.testing.util import SphinxTestApp

from .conftest import Open

pytestmark = pytest.mark.e2e

READING = pytest.mark.sphinx("html", testroot="reading", freshenv=True)
MARKED = '.daisy-secondary .daisy-toc-link[aria-current="location"]'


def marked(page: Page) -> str:
    """Wait for the scroll to settle, then name the heading On this page marks."""
    page.wait_for_timeout(800)
    return page.locator(MARKED).inner_text()


class TestOnThisPage:
    @READING
    def test_a_clicked_link_marks_its_own_heading(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html")

        page.locator(".daisy-secondary .daisy-toc-link", has_text="Third").click()

        assert marked(page) == "Third"

    @READING
    def test_opening_the_page_at_a_heading_marks_that_heading(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html#fourth")
        page.evaluate("window.scrollBy(0, 1)")

        assert marked(page) == "Fourth"

    @READING
    def test_scrolling_on_from_a_clicked_heading_marks_the_next_one(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html")
        page.locator(".daisy-secondary .daisy-toc-link", has_text="Second").click()
        marked(page)

        page.evaluate(
            "document.getElementById('third').scrollIntoView({block: 'start'})"
        )

        assert marked(page) == "Third"
