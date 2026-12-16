import re
from pathlib import Path
from typing import Any

import pytest
from sphinx.testing.util import SphinxTestApp
from test_templates.page import Page

from sphinx_daisyui.groups import group_pages
from sphinx_daisyui.navigation import SiteNavigation

GROUPS = pytest.mark.sphinx("html", testroot="groups", freshenv=True)
NO_INDEX_LINKS = pytest.mark.sphinx(
    "html",
    testroot="groups",
    freshenv=True,
    confoverrides={"html_theme_options": {"sidebar_index_links": False}},
)
CRUMBS = re.compile(r'<nav class="breadcrumbs.*?</nav>', re.DOTALL)


def groups(app: SphinxTestApp, index_links: bool = True) -> frozenset[str]:
    app.build()
    return group_pages(app.builder, index_links)


def menu(app: SphinxTestApp, docname: str = "index", **options: Any) -> Page:
    app.build()
    site = SiteNavigation(
        app.env,
        docname,
        app.builder,
        maxdepth=4,
        collapse=False,
        includehidden=True,
        groups=group_pages(app.builder, options.get("index_links", True)),
    )
    return Page(str(site.menu(1)))


def built(app: SphinxTestApp, name: str) -> Page:
    app.build()
    return Page.read(Path(app.outdir) / name)


def after_article(page: Page) -> Page:
    return Page(page.text[page.text.index("</article>") :])


class TestWhichPagesAreGroups:
    @GROUPS
    def test_by_default_only_a_page_that_asks_is_a_group(
        self, app: SphinxTestApp
    ) -> None:
        assert groups(app) == {"guide/index"}

    @GROUPS
    def test_turning_index_links_off_makes_every_index_page_a_group(
        self, app: SphinxTestApp
    ) -> None:
        assert groups(app, index_links=False) == {"guide/index", "notes/index"}

    @GROUPS
    def test_a_page_that_asks_for_a_link_stays_one_with_index_links_off(
        self, app: SphinxTestApp
    ) -> None:
        assert "reference/index" not in groups(app, index_links=False)

    @GROUPS
    def test_a_page_with_nothing_below_it_is_never_a_group(
        self, app: SphinxTestApp
    ) -> None:
        assert "plain" not in groups(app, index_links=False)

    @GROUPS
    def test_the_home_page_is_never_a_group(self, app: SphinxTestApp) -> None:
        assert "index" not in groups(app, index_links=False)


class TestTheGroupEntry:
    @GROUPS
    def test_a_group_has_no_link_to_its_page(self, app: SphinxTestApp) -> None:
        page = menu(app)

        assert "guide/index.html" not in page.order("href")
        assert "notes/index.html" in page.order("href")

    @GROUPS
    def test_a_group_is_one_button_that_opens_and_closes(
        self, app: SphinxTestApp
    ) -> None:
        page = menu(app)

        (group,) = page.classed("button", "daisy-nav-group")
        assert group["type"] == "button"
        assert "daisy-nav-toggle" in (group["class"] or "").split()
        assert group["aria-expanded"] == "false"
        assert "Guide" in page.text

    @GROUPS
    def test_the_pages_in_a_group_are_still_links(self, app: SphinxTestApp) -> None:
        hrefs = menu(app).order("href")

        assert "guide/one.html" in hrefs
        assert "guide/two.html" in hrefs

    @GROUPS
    def test_a_group_is_open_and_marked_current_on_its_own_page(
        self, app: SphinxTestApp
    ) -> None:
        (group,) = menu(app, "guide/index").classed("button", "daisy-nav-group")

        assert "menu-active" in (group["class"] or "").split()
        assert group["aria-expanded"] == "true"

    @GROUPS
    def test_a_group_is_open_and_on_the_path_on_a_page_below_it(
        self, app: SphinxTestApp
    ) -> None:
        (group,) = menu(app, "guide/one").classed("button", "daisy-nav-group")

        assert "daisy-on-path" in (group["class"] or "").split()
        assert group["aria-expanded"] == "true"

    @NO_INDEX_LINKS
    def test_the_built_sidebar_follows_the_theme_option(
        self, app: SphinxTestApp
    ) -> None:
        page = built(app, "index.html")

        assert len(page.classed("button", "daisy-nav-group")) == 2


class TestAGroupPage:
    @GROUPS
    def test_it_is_still_built_at_its_address(self, app: SphinxTestApp) -> None:
        page = built(app, "guide/index.html")

        assert "<h1>Guide" in page.text

    @GROUPS
    def test_next_leads_past_it(self, app: SphinxTestApp) -> None:
        links = after_article(built(app, "index.html")).find("a", rel="next")

        assert [link["href"] for link in links] == ["guide/one.html"]

    @GROUPS
    def test_previous_leads_past_it(self, app: SphinxTestApp) -> None:
        links = after_article(built(app, "guide/one.html")).find("a", rel="prev")

        assert [link["href"] for link in links] == ["../index.html"]

    @GROUPS
    def test_its_breadcrumb_names_it_without_a_link(self, app: SphinxTestApp) -> None:
        app.build()
        text = (Path(app.outdir) / "guide/one.html").read_text(encoding="utf-8")
        found = CRUMBS.search(text)
        assert found is not None
        crumbs = Page(found.group(0))

        assert "index.html" not in [link["href"] for link in crumbs.find("a")]
        assert "<span>Guide</span>" in crumbs.text
