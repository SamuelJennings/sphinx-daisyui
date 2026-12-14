"""A page that hides its heading through its file-wide metadata."""

from pathlib import Path

import pytest
from sphinx.testing.util import SphinxTestApp

from test_templates.page import Page

HIDDEN = "daisy-hide-page-heading"
TITLES = {
    "rst-true": "Hidden in reStructuredText",
    "myst-yes": "Hidden in MyST",
    "one": "Hidden with one",
    "off": "Shown when false",
    "plain": "Shown without the key",
}


def built(app: SphinxTestApp, name: str) -> Page:
    """Read a built page of the test site."""
    return Page.read(Path(app.outdir) / f"{name}.html")


def article_classes(page: Page) -> list[str]:
    """The class list of the page's content article."""
    (article,) = page.classed("article", "daisy-sphinx-content")
    return (article.get("class") or "").split()


@pytest.mark.sphinx("html", testroot="hide-heading", freshenv=True)
class TestHidePageHeading:
    def test_the_site_builds_without_a_warning(self, app: SphinxTestApp) -> None:
        app.build()
        assert app.warning.getvalue() == ""

    @pytest.mark.parametrize("name", ["rst-true", "myst-yes", "one", "headless"])
    def test_a_true_value_marks_the_page(self, app: SphinxTestApp, name: str) -> None:
        app.build()
        assert HIDDEN in article_classes(built(app, name))

    @pytest.mark.parametrize("name", ["off", "plain", "index", "genindex", "search"])
    def test_a_false_or_missing_value_leaves_the_page_alone(
        self, app: SphinxTestApp, name: str
    ) -> None:
        app.build()
        assert HIDDEN not in article_classes(built(app, name))

    @pytest.mark.parametrize("name", list(TITLES))
    def test_the_page_keeps_its_heading_and_title(
        self, app: SphinxTestApp, name: str
    ) -> None:
        app.build()
        page = built(app, name)
        heading = page.inside("article").text
        assert f"<h1>{TITLES[name]}<" in heading
        assert f"<title>{TITLES[name]}" in page.text

    @pytest.mark.parametrize("name", ["rst-true", "myst-yes", "one"])
    def test_the_navigation_names_the_page_by_its_heading(
        self, app: SphinxTestApp, name: str
    ) -> None:
        app.build()
        nav = built(app, "plain").inside("nav").text
        assert f'href="{name}.html"' in nav
        assert TITLES[name] in nav
