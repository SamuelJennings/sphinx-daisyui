import pytest
from playwright.sync_api import Page
from sphinx.testing.util import SphinxTestApp

from .conftest import Open

pytestmark = pytest.mark.e2e

OPTION = '[role="option"]'


def search_for(page: Page, words: str) -> None:
    """Open the dialog and type words, then wait for the results to be drawn."""
    page.keyboard.press("/")
    page.locator(".daisy-search-input").press_sequentially(words)
    page.wait_for_selector(OPTION)


class TestKeyboardChoice:
    @pytest.mark.sphinx("html", testroot="search")
    def test_arrow_up_with_nothing_chosen_picks_the_last_result(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html")
        search_for(page, "widget")
        options = page.locator(OPTION)
        assert options.count() >= 3

        page.keyboard.press("ArrowUp")

        marked = page.locator(f'{OPTION}[aria-selected="true"]')
        assert marked.count() == 1
        assert marked.get_attribute("id") == options.last.get_attribute("id")
        assert (
            page.locator(".daisy-search-input").get_attribute("aria-activedescendant")
            == options.last.get_attribute("id")
        )

    @pytest.mark.sphinx("html", testroot="search")
    def test_arrow_down_with_nothing_chosen_picks_the_first_result(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html")
        search_for(page, "widget")

        page.keyboard.press("ArrowDown")

        marked = page.locator(f'{OPTION}[aria-selected="true"]')
        assert marked.get_attribute("id") == page.locator(OPTION).first.get_attribute(
            "id"
        )

    @pytest.mark.sphinx("html", testroot="search")
    def test_typing_forgets_the_chosen_result_at_once(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html")
        search_for(page, "widget")
        page.keyboard.press("ArrowDown")
        field = page.locator(".daisy-search-input")
        assert field.get_attribute("aria-activedescendant")

        # Synchronously after the key, before the delayed search has run.
        page.evaluate(
            """() => {
              const field = document.querySelector(".daisy-search-input");
              field.value += "s";
              field.dispatchEvent(new Event("input", { bubbles: true }));
            }"""
        )

        assert field.get_attribute("aria-activedescendant") is None
        assert page.locator(f'{OPTION}[aria-selected="true"]').count() == 0
