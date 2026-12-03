"""The ``list`` and ``list-row`` directives, drawn as daisyUI's list."""

import html
import re
from pathlib import Path

import pytest
from sphinx.testing.util import SphinxTestApp
from test_templates.page import Page

from .test_timeline import HOSTILE, items, timelines, whole

SITE = pytest.mark.sphinx("html", testroot="directives", freshenv=True)
WARNINGS = pytest.mark.sphinx("html", testroot="directives-warnings", freshenv=True)


def lists(text: str) -> list[str]:
    """Return each daisyUI list in some markup, as its markup."""
    starts = [
        m.start()
        for m in re.finditer(r'<ul class="(?:[^"]*\s)?list(?:\s[^"]*)?"', text)
    ]
    return [whole(text, "ul", start) for start in starts]


def page(app: SphinxTestApp, name: str) -> str:
    app.build()
    return (Path(app.outdir) / name).read_text(encoding="utf-8")


@SITE
class TestList:
    def test_one_list_with_a_row_per_directive_in_order(
        self, app: SphinxTestApp
    ) -> None:
        drawn = lists(page(app, "rst.html"))[0]
        found = items(drawn)
        assert len(found) == 2
        assert all(Page(row).tags[0] == ("li", {"class": "list-row"}) for row in found)
        assert "Row one" in found[0]
        assert "Row two" in found[1]
        assert "commented-out" not in drawn

    def test_it_is_a_list_inside_the_escape_class(self, app: SphinxTestApp) -> None:
        drawn = Page(lists(page(app, "rst.html"))[0]).tags[0]
        assert drawn[0] == "ul"
        assert "daisy-sphinx-escape" in (drawn[1]["class"] or "").split()
        assert drawn[1].get("role") == "list"

    def test_each_part_of_a_row_is_one_of_its_columns(self, app: SphinxTestApp) -> None:
        first = items(lists(page(app, "rst.html"))[0])[0]
        inner = first[first.index(">") + 1 : first.rindex("</li>")]
        parts = []
        at = 0
        while (start := inner.find("<div", at)) != -1:
            parts.append(whole(inner, "div", start))
            at = start + len(parts[-1])
        assert len(parts) == 3
        assert "Row one" in parts[0]
        assert "Row badge" in parts[1]
        assert "https://example.org/row" in parts[2]
        # Each part is one column of daisyUI's row grid, so none is nested in another.
        assert all(Page(part).tags[0][0] == "div" for part in parts)

    def test_row_content_is_escaped(self, app: SphinxTestApp) -> None:
        drawn = lists(page(app, "rst.html"))[0]
        assert HOSTILE not in drawn
        assert "<b>" not in drawn

    def test_a_list_inside_a_timeline_item_is_drawn_as_a_list(
        self, app: SphinxTestApp
    ) -> None:
        text = page(app, "rst.html")
        nested = timelines(app, "rst.html")[-1]
        assert len(lists(nested)) == 1
        assert "Nested row" in lists(nested)[0]
        assert len(lists(text)) == 2

    def test_the_myst_form_draws_the_same_list(self, app: SphinxTestApp) -> None:
        (drawn,) = lists(page(app, "myst.html"))
        assert len(items(drawn)) == 1
        assert Page(drawn).find("a", href="https://example.org/myst-row")
        assert f"MyST row {HOSTILE}" in html.unescape(drawn)
        assert HOSTILE not in drawn


@WARNINGS
class TestWarnings:
    def build(self, app: SphinxTestApp) -> tuple[list[str], str]:
        app.build()
        drawn = (Path(app.outdir) / "lists.html").read_text(encoding="utf-8")
        return app.warning.getvalue().splitlines(), drawn

    def test_an_empty_list_warns_and_draws_nothing(self, app: SphinxTestApp) -> None:
        warnings, drawn = self.build(app)
        assert any("lists.rst:4" in line and "empty" in line for line in warnings)
        assert len(lists(drawn)) == 1

    def test_content_that_is_not_a_row_warns_with_its_line(
        self, app: SphinxTestApp
    ) -> None:
        warnings, drawn = self.build(app)
        assert any("lists.rst:8" in line and "list-row" in line for line in warnings)
        assert "A paragraph that is not a row." not in drawn

    def test_an_empty_row_warns_and_is_left_out(self, app: SphinxTestApp) -> None:
        warnings, drawn = self.build(app)
        assert any("lists.rst:10" in line and "empty" in line for line in warnings)
        (kept,) = lists(drawn)
        assert len(items(kept)) == 1
        assert "Kept row" in kept

    def test_a_row_outside_a_list_warns_and_draws_nothing(
        self, app: SphinxTestApp
    ) -> None:
        warnings, drawn = self.build(app)
        assert any("lists.rst:16" in line and "list-row" in line for line in warnings)
        assert "Row outside any list" not in drawn
