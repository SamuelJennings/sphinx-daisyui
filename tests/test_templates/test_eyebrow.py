"""The line above a page's title, as the built pages carry it."""

import json
import re
from collections.abc import Iterator
from pathlib import Path

import pytest
from ablog.blog import Blog
from sphinx.testing.util import SphinxTestApp

from test_templates.page import Page

EYEBROW = "daisy-sphinx-eyebrow"
GROUP = "daisy-sphinx-title-group"
PARAGRAPH = re.compile(rf'<p class="{EYEBROW}">(.*?)</p>', re.DOTALL)
GROUPS = re.compile(rf'<hgroup class="{GROUP}">(.*?)</hgroup>', re.DOTALL)
TEXT_PAGES = {"markdown-text", "rst-text", "quoted", "other-language"}


def section(value: str) -> pytest.MarkDecorator:
    return pytest.mark.sphinx(
        "html",
        testroot="eyebrow",
        freshenv=True,
        confoverrides={"html_theme_options": {"page_eyebrow": value}},
    )


SECTION = section("section")
UNSET = pytest.mark.sphinx("html", testroot="eyebrow", freshenv=True)


def read(app: SphinxTestApp, name: str) -> str:
    app.build()
    return (Path(app.outdir) / f"{name}.html").read_text(encoding="utf-8")


def eyebrows(text: str) -> list[str]:
    return PARAGRAPH.findall(text)


class TestUnset:
    @UNSET
    def test_no_page_has_an_eyebrow_or_a_heading_group(
        self, app: SphinxTestApp
    ) -> None:
        app.build()

        for path in Path(app.outdir).rglob("*.html"):
            if path.stem in TEXT_PAGES:
                continue
            text = path.read_text(encoding="utf-8")
            assert EYEBROW not in text
            assert "<hgroup" not in text

    @UNSET
    def test_the_option_unset_builds_without_a_warning(
        self, app: SphinxTestApp
    ) -> None:
        app.build()

        assert app.warning.getvalue() == ""


class TestSection:
    @SECTION
    @pytest.mark.parametrize(
        "name", ["guide/page", "guide/deep/page", "reference/item"]
    )
    def test_a_page_below_a_section_names_it_before_the_title(
        self, app: SphinxTestApp, name: str
    ) -> None:
        (group,) = GROUPS.findall(read(app, name))

        assert group.startswith(f'<p class="{EYEBROW}"><a')
        assert group.index(EYEBROW) < group.index("<h1")

    @SECTION
    @pytest.mark.parametrize("name", ["index", "top", "orphan", "guide/index"])
    def test_a_page_in_no_section_has_none(self, app: SphinxTestApp, name: str) -> None:
        text = read(app, name)

        assert EYEBROW not in text
        assert "<hgroup" not in text

    @SECTION
    def test_the_link_goes_to_the_section_and_comes_before_the_titles_link(
        self, app: SphinxTestApp
    ) -> None:
        text = read(app, "guide/deep/page")
        (group,) = GROUPS.findall(text)
        links = Page(group).find("a")

        assert links[0]["href"] == "../index.html"
        assert links[1].get("class") == "headerlink"

    @SECTION
    def test_only_the_first_top_level_heading_has_one(self, app: SphinxTestApp) -> None:
        text = read(app, "guide/two-headings")

        assert len(eyebrows(text)) == 1
        assert text.count("<h1") == 2

    @SECTION
    def test_the_section_is_named_as_the_navigation_names_it(
        self, app: SphinxTestApp
    ) -> None:
        (found,) = eyebrows(read(app, "reference/item"))

        assert "Reference manual" in found

    @SECTION
    def test_a_hidden_heading_page_has_the_name_without_a_link(
        self, app: SphinxTestApp
    ) -> None:
        text = read(app, "guide/hidden-heading")
        (found,) = eyebrows(text)

        assert "<a" not in found
        assert "Guide" in found

    @SECTION
    def test_the_site_builds_without_a_warning(self, app: SphinxTestApp) -> None:
        app.build()

        assert app.warning.getvalue() == ""

    @SECTION
    def test_the_title_the_navigation_and_the_search_index_are_unchanged(
        self, app: SphinxTestApp, make_app: type[SphinxTestApp], tmp_path: Path
    ) -> None:
        app.build()
        plain = make_app(
            "html",
            srcdir=app.srcdir,
            builddir=tmp_path / "plain",
            confoverrides={"html_theme_options": {"page_eyebrow": ""}},
            freshenv=True,
        )
        plain.build()
        title = re.compile(r"<title>.*?</title>", re.DOTALL)
        nav = re.compile(r"<nav\b.*?</nav>", re.DOTALL)

        for name in ["guide/page", "guide/deep/page", "reference/item", "index"]:
            with_eyebrow = (Path(app.outdir) / f"{name}.html").read_text("utf-8")
            without = (Path(plain.outdir) / f"{name}.html").read_text("utf-8")
            assert title.findall(with_eyebrow) == title.findall(without)
            navs = nav.findall(without)
            assert navs
            assert nav.findall(with_eyebrow) == navs
        assert (Path(app.outdir) / "searchindex.js").read_bytes() == (
            Path(plain.outdir) / "searchindex.js"
        ).read_bytes()

    @pytest.mark.sphinx(
        "json",
        testroot="eyebrow",
        freshenv=True,
        confoverrides={"html_theme_options": {"page_eyebrow": "section"}},
    )
    def test_a_json_build_carries_the_eyebrow(self, app: SphinxTestApp) -> None:
        app.build()
        data = json.loads(
            (Path(app.outdir) / "guide" / "page.fjson").read_text(encoding="utf-8")
        )

        assert EYEBROW in data["body"]


class TestText:
    @SECTION
    def test_a_quoted_word_that_looks_like_off_is_the_text(
        self, app: SphinxTestApp
    ) -> None:
        assert eyebrows(read(app, "guide/quoted")) == ["No"]

    @SECTION
    @pytest.mark.parametrize("name", ["guide/markdown-text", "guide/rst-text"])
    def test_text_is_escaped_and_not_linked(
        self, app: SphinxTestApp, name: str
    ) -> None:
        (found,) = eyebrows(read(app, name))

        assert "Fish &amp; &lt;Chips&gt;" in found
        assert "<a" not in found
        assert "<Chips>" not in found

    @UNSET
    def test_eyebrow_lang_is_the_paragraph_s_language(self, app: SphinxTestApp) -> None:
        text = read(app, "guide/other-language")

        assert f'<p class="{EYEBROW}" lang="de">Eine Fahrkarte kaufen</p>' in text

    @UNSET
    def test_text_draws_without_the_option(self, app: SphinxTestApp) -> None:
        (found,) = eyebrows(read(app, "guide/markdown-text"))

        assert "Fish &amp; &lt;Chips&gt;" in found

    @SECTION
    @pytest.mark.parametrize("name", ["guide/off", "guide/empty"])
    def test_an_off_value_in_markdown_removes_the_section_eyebrow(
        self, app: SphinxTestApp, name: str
    ) -> None:
        assert EYEBROW not in read(app, name)

    @UNSET
    def test_the_field_is_not_drawn_as_a_field(self, app: SphinxTestApp) -> None:
        text = read(app, "guide/rst-text")

        assert "field-list" not in text
        assert "<h1" in text


class TestAblogPosts:
    @pytest.fixture(autouse=True)
    def fresh_blog(self) -> Iterator[None]:
        """Forget the posts of earlier builds: ABlog keeps them for the process."""
        Blog._dict.clear()
        yield
        Blog._dict.clear()

    @pytest.mark.sphinx("html", testroot="ablog-eyebrow", freshenv=True)
    def test_a_post_carries_its_category_as_a_link_in_the_title_group(
        self, app: SphinxTestApp
    ) -> None:
        text = read(app, "posts/categorised")

        group = GROUPS.findall(text)
        assert len(group) == 1
        link = re.search(
            r'<a [^>]*href="([^"]*)"[^>]*>Notes</a>', eyebrows(group[0])[0]
        )
        assert link is not None
        assert link.group(1) == "../blog/category/notes.html"
        assert group[0].index(EYEBROW) < group[0].index("<h1")

    @pytest.mark.sphinx("html", testroot="ablog-eyebrow", freshenv=True)
    def test_pages_ablog_writes_carry_no_eyebrow(self, app: SphinxTestApp) -> None:
        app.build()

        for name in ["blog", "blog/category", "blog/category/notes", "blog/archive"]:
            text = (Path(app.outdir) / f"{name}.html").read_text(encoding="utf-8")
            assert EYEBROW not in text

    @pytest.mark.sphinx("html", testroot="ablog-eyebrow", freshenv=True)
    def test_a_category_is_written_escaped(self, app: SphinxTestApp) -> None:
        found = eyebrows(read(app, "posts/hostile"))

        assert len(found) == 1
        assert "<b>" not in found[0]
        assert "&lt;b&gt;&amp;" in found[0]
