"""The ``timeline`` and ``timeline-item`` directives, drawn as daisyUI's timeline."""

import html
import re
from pathlib import Path

import pytest
from markupsafe import escape
from sphinx.testing.util import SphinxTestApp
from test_templates.page import Page

HOSTILE = '<b>&"'
SITE = pytest.mark.sphinx("html", testroot="directives", freshenv=True)
WARNINGS = pytest.mark.sphinx("html", testroot="directives-warnings", freshenv=True)


def whole(text: str, tag: str, start: int) -> str:
    """Read one element from its start tag, counting nested ones of its kind."""
    depth = 0
    for match in re.finditer(rf"<(/?){tag}\b[^>]*>", text[start:]):
        depth += -1 if match[1] else 1
        if depth == 0:
            return text[start : start + match.end()]
    raise AssertionError(f"<{tag}> is never closed")


def timelines(app: SphinxTestApp, name: str) -> list[str]:
    """Build the site and return each timeline on a page, as its markup."""
    app.build()
    text = (Path(app.outdir) / name).read_text(encoding="utf-8")
    starts = [m.start() for m in re.finditer(r'<ul class="timeline\b', text)]
    return [whole(text, "ul", start) for start in starts]


def items(timeline: str) -> list[str]:
    """Split a timeline's markup into its items, the list's own children."""
    found, at = [], timeline.index(">") + 1
    while (start := timeline.find("<li", at)) != -1:
        item = whole(timeline, "li", start)
        found.append(item)
        at = start + len(item)
    return found


@SITE
class TestTimeline:
    def test_the_items_form_one_list_in_the_order_written(
        self, app: SphinxTestApp
    ) -> None:
        first = timelines(app, "rst.html")[0]
        assert len(Page(first).classed("ul", "timeline")) == 1
        drawn = items(first)
        assert len(drawn) == 3
        assert [re.search(r"(First|Second|Third)", item)[1] for item in drawn] == [
            "First",
            "Second",
            "Third",
        ]

    def test_it_is_a_list_inside_the_escape_class(self, app: SphinxTestApp) -> None:
        app.build()
        text = (Path(app.outdir) / "rst.html").read_text(encoding="utf-8")
        outer = Page(text).classed("div", "daisy-timeline")
        assert len(outer) == 4
        assert all("daisy-sphinx-escape" in (div["class"] or "") for div in outer)
        for timeline in Page(text).classed("ul", "timeline"):
            assert timeline.get("role") == "list"

    def test_a_comment_inside_is_left_out_without_a_warning(
        self, app: SphinxTestApp
    ) -> None:
        first = timelines(app, "rst.html")[0]
        assert "commented-out" not in first
        assert app.warning.getvalue() == ""

    def test_each_item_has_a_marker_and_lines_hidden_from_screen_readers(
        self, app: SphinxTestApp
    ) -> None:
        first = Page(timelines(app, "rst.html")[0])
        markers = first.classed("div", "timeline-middle")
        assert len(markers) == 3
        assert all(svg.get("aria-hidden") == "true" for svg in first.find("svg"))
        lines = first.find("hr")
        # Each item but the first has a line above it, and each but the last one below.
        assert len(lines) == 4
        assert all(line.get("aria-hidden") == "true" for line in lines)

    def test_one_item_draws_no_line(self, app: SphinxTestApp) -> None:
        alone = timelines(app, "rst.html")[2]
        assert len(items(alone)) == 1
        assert Page(alone).find("hr") == []

    def test_date_place_and_badge_are_drawn_when_set(self, app: SphinxTestApp) -> None:
        first = items(timelines(app, "rst.html")[0])[0]
        for value in ("Date", "Place", "Badge"):
            assert str(escape(f"{value} {HOSTILE}")) in first
        assert len(Page(first).classed("span", "badge")) == 1

    def test_date_place_and_badge_are_absent_when_not_set(
        self, app: SphinxTestApp
    ) -> None:
        second = items(timelines(app, "rst.html")[0])[1]
        assert "Second" in second
        assert Page(second).classed("span", "badge") == []
        assert "Date" not in second
        assert "Place" not in second

    def test_every_value_is_escaped(self, app: SphinxTestApp) -> None:
        first = timelines(app, "rst.html")[0]
        assert HOSTILE not in first
        assert "<b>" not in first
        assert str(escape(f"First {HOSTILE}")) in first

    def test_the_body_keeps_its_list_and_links(self, app: SphinxTestApp) -> None:
        first = Page(items(timelines(app, "rst.html")[0])[0])
        assert first.find("a", href="https://example.org/first")
        assert len(first.find("li")) == 3  # the item and its two list entries

    def test_an_item_name_is_its_id(self, app: SphinxTestApp) -> None:
        first = Page(timelines(app, "rst.html")[0])
        assert first.order("id")[:2] == ["first-item", "second-item"]

    def test_items_alternate_sides_unless_compact(self, app: SphinxTestApp) -> None:
        wide, compact = timelines(app, "rst.html")[:2]
        assert Page(wide).classed("ul", "max-md:timeline-compact")
        sides = [
            "start" if Page(item).classed("div", "timeline-start") else "end"
            for item in items(wide)
        ]
        assert sides == ["start", "end", "start"]
        assert Page(compact).classed("ul", "timeline-compact")
        assert not Page(compact).classed("div", "timeline-start")
        assert len(Page(compact).classed("div", "timeline-end")) == 2

    def test_the_myst_form_draws_the_same_timeline(self, app: SphinxTestApp) -> None:
        (myst,) = timelines(app, "myst.html")
        page = Page(myst)
        assert page.classed("ul", "timeline-compact")
        assert len(items(myst)) == 2
        assert page.order("id")[0] == "myst-one"
        assert page.find("a", href="https://example.org/myst")
        assert str(escape(f"MyST one {HOSTILE}")) in myst
        assert HOSTILE not in myst


@SITE
class TestNames:
    def test_a_ref_to_an_item_takes_its_title(self, app: SphinxTestApp) -> None:
        app.build()
        page = Page.read(Path(app.outdir) / "links.html")
        assert page.find("a", href="rst.html#first-item")
        shown = re.search(
            r'href="rst.html#first-item"><span[^>]*>(.*?)</span>', page.text
        )
        assert shown is not None
        assert HOSTILE not in shown[1]
        assert html.unescape(shown[1]) == f"First {HOSTILE}"

    def test_a_ref_with_a_title_keeps_that_title(self, app: SphinxTestApp) -> None:
        app.build()
        page = Page.read(Path(app.outdir) / "links.html")
        assert page.find("a", href="myst.html#myst-one")
        assert "Given title" in page.text


@WARNINGS
class TestWarnings:
    def build(self, app: SphinxTestApp) -> list[str]:
        app.build()
        return app.warning.getvalue().splitlines()

    def test_an_empty_timeline_warns_and_draws_nothing(
        self, app: SphinxTestApp
    ) -> None:
        warnings = self.build(app)
        assert any("empty.rst:4" in line and "empty" in line for line in warnings)
        page = (Path(app.outdir) / "empty.html").read_text(encoding="utf-8")
        assert "timeline-middle" not in page
        assert "Text after the empty timeline." in page

    def test_content_that_is_not_an_item_warns_with_its_line(
        self, app: SphinxTestApp
    ) -> None:
        warnings = self.build(app)
        assert any("stray.rst:6" in line and "timeline" in line for line in warnings)
        page = (Path(app.outdir) / "stray.html").read_text(encoding="utf-8")
        assert "A paragraph that is not an item." not in page
        assert "Kept" in page

    def test_an_item_outside_a_timeline_warns_and_draws_nothing(
        self, app: SphinxTestApp
    ) -> None:
        warnings = self.build(app)
        assert any(
            "stray.rst:12" in line and "timeline-item" in line for line in warnings
        )
        page = (Path(app.outdir) / "stray.html").read_text(encoding="utf-8")
        assert "Outside" not in page

    def test_a_warning_in_an_included_file_names_that_file(
        self, app: SphinxTestApp
    ) -> None:
        warnings = self.build(app)
        assert any("_empty.txt:2" in line and "empty" in line for line in warnings)

    def test_an_item_left_out_leaves_no_link_to_it(self, app: SphinxTestApp) -> None:
        warnings = self.build(app)
        page = (Path(app.outdir) / "stray.html").read_text(encoding="utf-8")
        assert "#stray-name" not in page
        assert any("stray-name" in line for line in warnings)

    def test_one_name_on_two_pages_gives_sphinxs_duplicate_label_warning(
        self, app: SphinxTestApp
    ) -> None:
        warnings = self.build(app)
        assert any("duplicate label shared-name" in line for line in warnings)

    def test_one_name_twice_on_a_page_gives_a_duplicate_warning(
        self, app: SphinxTestApp
    ) -> None:
        warnings = self.build(app)
        assert any(
            "twice.rst" in line and "duplicate" in line.lower() for line in warnings
        )


@SITE
class TestStylesheet:
    def test_the_shipped_stylesheet_draws_the_timeline(
        self, app: SphinxTestApp
    ) -> None:
        app.build()
        stylesheet = Path(app.outdir) / "_static" / "styles" / "sphinx-daisyui.css"
        css = stylesheet.read_text(encoding="utf-8")
        for name in (
            ".timeline-snap-icon",
            ".max-md\\:timeline-compact",
            ".badge-accent",
        ):
            assert name in css
