from typing import Any

import pytest
from sphinx.testing.util import SphinxTestApp

from .conftest import Open

pytestmark = pytest.mark.e2e

BANNER = "[data-daisy-version-banner]"
NAME = "2.0 $' latest"


def banner(**switcher: str) -> pytest.MarkDecorator:
    """Build the versions site with the banner on and a file naming the versions."""
    values: dict[str, Any] = {
        "switcher": {"json_url": "_static/banner.json", **switcher},
        "show_version_warning_banner": True,
    }
    return pytest.mark.sphinx(
        "html",
        testroot="versions",
        freshenv=True,
        confoverrides={"html_theme_options": values},
    )


class TestVersionBanner:
    @banner(version_match="1.0")
    def test_a_version_name_is_written_as_the_file_gives_it(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html")

        page.wait_for_selector(f"{BANNER}:not([hidden])")
        assert NAME in page.locator(BANNER).inner_text()

    @banner()
    def test_a_build_without_a_version_match_shows_no_banner(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html")
        page.wait_for_selector("[data-daisy-version-list] li", state="attached")

        assert page.locator(BANNER).is_hidden()
