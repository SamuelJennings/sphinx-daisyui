"""ABlog's pages drawn by the theme's own templates."""

import json
import re
from collections.abc import Iterator
from pathlib import Path

import pytest
from ablog.blog import Blog
from babel.messages import Catalog
from babel.messages.mofile import write_mo
from sphinx.testing.util import SphinxTestApp

from .page import Page

HOSTILE = '<b>&"'

BLOG = pytest.mark.sphinx("html", testroot="ablog", freshenv=True)
OVERRIDE = pytest.mark.sphinx("html", testroot="ablog-override", freshenv=True)

CATALOGS = [
    "blog/tag.html",
    "blog/category.html",
    "blog/author.html",
    "blog/location.html",
    "blog/language.html",
    "blog/archive.html",
]
COLLECTIONS = [
    "blog/tag/python.html",
    "blog/category/notes.html",
    "blog/author/bob.html",
    "blog/location/berlin.html",
    "blog/language/german.html",
    "blog/2025.html",
    "blog.html",
    "blog/drafts.html",
]


@pytest.fixture(autouse=True)
def fresh_blog() -> Iterator[None]:
    """Forget the posts of earlier builds: ABlog keeps them for the whole process."""
    Blog._dict.clear()
    yield
    Blog._dict.clear()


def build(app: SphinxTestApp) -> Path:
    app.build()
    return Path(app.outdir)


def article(out: Path, name: str) -> Page:
    """Read what a page's article holds."""
    return Page.read(out / name).inside("article")


def hrefs(page: Page) -> list[str | None]:
    return [a.get("href") for a in page.find("a")]


def named_nav(page: Page, name: str) -> Page:
    """Read what the navigation of this name holds."""
    start = page.text.index(f'aria-label="{name}"')
    return Page(page.text[start : page.text.index("</nav>", start)])


def footer_nav(out: Path, name: str) -> dict[str, str | None]:
    """Find the previous and next links at the foot of a post."""
    nav = named_nav(article(out, name), "Previous and next post")
    return {
        rel: found[0]["href"]
        for rel in ("prev", "next")
        if (found := nav.find("a", rel=rel))
    }


class TestBlogBuilds:
    @BLOG
    def test_the_blog_builds_without_a_warning(self, app: SphinxTestApp) -> None:
        out = build(app)

        assert app.warning.getvalue() == ""
        assert (out / "blog" / "tag" / "python.html").exists()


class TestTheThemesTemplates:
    @BLOG
    def test_every_generated_page_dates_its_posts_in_the_page(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        for name in CATALOGS + COLLECTIONS[:-1]:
            dated = article(out, name).find("time")
            assert dated, name
            assert all(
                re.fullmatch(r"\d{4}-\d{2}-\d{2}", t["datetime"] or "") for t in dated
            ), name

    @BLOG
    def test_the_generated_pages_sit_inside_the_themes_page(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        for name in CATALOGS + COLLECTIONS:
            page = Page.read(out / name)
            assert page.find("main", id="main-content"), name

    @OVERRIDE
    def test_a_sites_own_context_values_reach_its_templates(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        for name in ("index.html", "posts/only.html"):
            shown = Page.read(out / name).having("data-site-blog")
            assert [t["data-site-blog"] for t in shown] == ["the site's own value"]

    @OVERRIDE
    def test_a_sites_own_template_wins(self, app: SphinxTestApp) -> None:
        out = build(app)

        assert Page.read(out / "blog/tag.html").having("data-site-own-catalog")


class TestPostHead:
    @BLOG
    def test_a_post_links_the_blogs_feed_with_its_title_escaped(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        feeds = Page.read(out / "posts/second.html").find(
            "link", rel="alternate", type="application/atom+xml"
        )
        assert [f["href"] for f in feeds] == ["../blog/atom.xml"]
        assert feeds[0]["title"] == f"Notes {HOSTILE}"

    @pytest.mark.sphinx(
        "html",
        testroot="ablog",
        freshenv=True,
        confoverrides={"fontawesome_link_cdn": "https://example.org/fa.css"},
    )
    def test_a_post_loads_font_awesome_when_the_site_asks(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        page = Page.read(out / "posts/second.html")
        assert page.find("link", rel="stylesheet", href="https://example.org/fa.css")

    @BLOG
    def test_a_site_without_comments_shows_none(self, app: SphinxTestApp) -> None:
        out = build(app)

        assert not Page.read(out / "posts/second.html").find("div", id="disqus_thread")


DISQUS = pytest.mark.sphinx(
    "html",
    testroot="ablog",
    freshenv=True,
    confoverrides={"disqus_shortname": f"short{HOSTILE}</script>"},
)


class TestComments:
    @DISQUS
    def test_a_published_post_carries_the_comment_thread(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        assert Page.read(out / "posts/second.html").find("div", id="disqus_thread")

    @DISQUS
    def test_a_draft_and_a_page_that_is_not_a_post_carry_none(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        assert not Page.read(out / "posts/draft.html").find("div", id="disqus_thread")
        assert not Page.read(out / "index.html").find("div", id="disqus_thread")

    @DISQUS
    def test_the_values_in_the_comment_script_stay_inside_their_strings(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        text = (out / "posts/second.html").read_text(encoding="utf-8")
        shortname = re.search(r"var disqus_shortname = (.*?);\n", text)
        assert shortname is not None
        assert json.loads(shortname.group(1)) == f"short{HOSTILE}</script>"
        assert f"short{HOSTILE}" not in text


class TestPreviousAndNext:
    @BLOG
    def test_a_post_links_the_posts_either_side(self, app: SphinxTestApp) -> None:
        out = build(app)

        assert footer_nav(out, "posts/second.html") == {
            "prev": "first.html",
            "next": "third.html",
        }

    @BLOG
    def test_the_first_and_last_posts_carry_only_the_link_that_exists(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        assert footer_nav(out, "posts/first.html") == {"next": "second.html"}
        assert footer_nav(out, "posts/elsewhere.html") == {"prev": "third.html"}

    @BLOG
    def test_a_draft_links_neither(self, app: SphinxTestApp) -> None:
        out = build(app)

        page = article(out, "posts/draft.html")
        assert not page.find("a", rel="prev")
        assert not page.find("a", rel="next")

    @BLOG
    def test_the_links_are_labelled_and_the_titles_escaped(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        nav = named_nav(article(out, "posts/second.html"), "Previous and next post")
        labels = re.findall(r">\s*([^<>]+?)\s*<", nav.text)
        assert "Previous" in labels
        assert "Next" in labels
        assert "First &lt;b&gt;&amp;" in nav.text
        assert not nav.find("b")

    @pytest.mark.sphinx(
        "html",
        testroot="ablog",
        freshenv=True,
        confoverrides={"post_show_prev_next": False},
    )
    def test_a_site_can_turn_them_off(self, app: SphinxTestApp) -> None:
        out = build(app)

        page = article(out, "posts/second.html")
        assert not page.find("a", rel="prev")
        assert not page.find("a", rel="next")

    @pytest.mark.sphinx(
        "html",
        testroot="ablog",
        freshenv=True,
        confoverrides={"fontawesome_link_cdn": "https://example.org/fa.css"},
    )
    def test_they_carry_font_awesome_icons_when_the_site_turns_them_on(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        nav = named_nav(article(out, "posts/second.html"), "Previous and next post")
        icons = nav.find("i")
        assert len(icons) == 2
        assert all(i.get("aria-hidden") == "true" for i in icons)

    @BLOG
    def test_they_carry_no_icons_otherwise(self, app: SphinxTestApp) -> None:
        out = build(app)

        nav = named_nav(article(out, "posts/second.html"), "Previous and next post")
        assert not nav.find("i")


def sidebar(out: Path, name: str) -> Page:
    """Read what the site navigation sidebar holds, where the post information sits."""
    page = Page.read(out / name)
    start = page.text.index('class="daisy-area-primary"')
    return Page(page.text[start : page.text.index("</aside>", start)])


class TestPostInformation:
    @BLOG
    def test_it_lists_the_posts_date_and_every_collection_it_is_in(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        first = sidebar(out, "posts/first.html")
        assert [t["datetime"] for t in first.find("time")] == ["2025-03-01"]
        assert set(hrefs(first)) >= {
            "../blog/author/ann-b.html",
            "../blog/location/berlin.html",
            "../blog/category/notes.html",
            "../blog/tag/python.html",
            "../blog/tag/btag.html",
        }
        second = sidebar(out, "posts/second.html")
        assert [t["datetime"] for t in second.find("time")] == [
            "2025-06-15",
            "2025-07-01",
        ]
        assert "../blog/language/german.html" in hrefs(second)

    @BLOG
    def test_a_draft_is_marked_as_such(self, app: SphinxTestApp) -> None:
        out = build(app)

        draft = sidebar(out, "posts/draft.html")
        assert not draft.find("time")
        assert "Draft" in draft.text

    @BLOG
    def test_it_is_a_list_with_a_row_for_each_kind_of_collection(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        first = sidebar(out, "posts/first.html")
        card = Page(first.text[first.text.index("<time") :])
        assert len(card.find("ul")) == 1
        assert len(card.find("li")) == 4

    @BLOG
    def test_every_name_reaches_the_page_escaped(self, app: SphinxTestApp) -> None:
        out = build(app)

        first = sidebar(out, "posts/first.html")
        assert not first.find("b")
        assert first.text.count("&lt;b&gt;&amp;") >= 2

    @BLOG
    def test_a_page_that_is_not_a_post_shows_none(self, app: SphinxTestApp) -> None:
        out = build(app)

        assert not sidebar(out, "index.html").find("time")


class TestEscaping:
    @BLOG
    def test_no_name_or_title_reaches_a_generated_page_as_markup(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        for name in [
            "blog/tag.html",
            "blog/category.html",
            "blog/author.html",
            "blog/tag/btag.html",
            "blog/category/bcategory.html",
        ]:
            page = article(out, name)
            assert not page.find("b"), name
            assert "&lt;b&gt;&amp;" in page.text, name


def postlinks(page: Page) -> list[str | None]:
    """List the hrefs of the posts in a page's rows, in order."""
    return [
        a.get("href")
        for a in page.find("a")
        if (a.get("href") or "").startswith(
            ("../posts/", "posts/", "../../posts/", "https:")
        )
    ]


class TestRows:
    @BLOG
    def test_a_collection_lists_its_posts_newest_first(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        assert postlinks(article(out, "blog/tag/python.html")) == [
            "../../posts/second.html",
            "../../posts/first.html",
        ]

    @BLOG
    def test_every_post_is_a_row_with_its_title_and_date(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        page = article(out, "blog/category/notes.html")
        rows = page.text.split("<li")[1:]
        assert len(rows) == 2
        assert all("<time" in row and "<a " in row for row in rows)

    @BLOG
    def test_a_row_links_the_categories_of_its_post(self, app: SphinxTestApp) -> None:
        out = build(app)

        page = article(out, "blog/tag/python.html")
        rows = page.text[: page.text.index("</ul>")].split("<li")[1:]
        assert [hrefs(Page(row)) for row in rows] == [
            ["../../posts/second.html", "../category/bcategory.html"],
            ["../../posts/first.html", "../category/notes.html"],
        ]

    @BLOG
    def test_a_post_written_elsewhere_links_there(self, app: SphinxTestApp) -> None:
        out = build(app)

        assert "https://example.org/elsewhere" in hrefs(article(out, "blog.html"))

    @BLOG
    def test_a_draft_is_marked_in_place_of_its_date(self, app: SphinxTestApp) -> None:
        out = build(app)

        page = article(out, "blog/drafts.html")
        assert postlinks(page) == ["../posts/draft.html"]
        assert not page.find("time")
        row = page.text[page.text.index("<li") :]
        assert "Draft" in row

    @BLOG
    def test_a_category_with_no_page_is_named_but_not_linked(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        assert not (out / "blog/category/lonely.html").exists()
        page = article(out, "blog/drafts.html")
        assert "Lonely" in page.text
        assert not [h for h in hrefs(page) if h and "lonely" in h]

    @OVERRIDE
    def test_an_empty_collection_says_so_rather_than_listing_nothing(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        page = article(out, "blog/drafts.html")
        assert not page.find("ul")
        assert page.find("p")


class TestBrowseLinks:
    @BLOG
    def test_a_collection_ends_with_links_to_every_post_and_the_indexes(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        nav = named_nav(article(out, "blog/tag/python.html"), "Browse the posts")
        assert hrefs(nav) == ["../../blog.html", "../tag.html", "../category.html"]

    @BLOG
    def test_the_page_of_every_post_does_not_link_itself(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        nav = named_nav(article(out, "blog.html"), "Browse the posts")
        assert hrefs(nav) == ["blog/tag.html", "blog/category.html"]


class TestCatalog:
    @BLOG
    def test_it_opens_with_a_named_navigation_of_jump_links(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        page = article(out, "blog/tag.html")
        nav = named_nav(page, "Tags")
        targets = hrefs(nav)
        assert targets == ["#tag-btag", "#tag-python", "#tag-sphinx"]
        assert all(page.find("section", id=t[1:]) for t in targets if t)

    @BLOG
    def test_each_jump_link_shows_how_many_posts_its_group_holds(
        self, app: SphinxTestApp
    ) -> None:
        out = build(app)

        nav = named_nav(article(out, "blog/tag.html"), "Tags")
        counts = re.findall(r"#tag-(\w+)\".*?>(\d+)<", nav.text, re.S)
        assert dict(counts) == {"btag": "1", "python": "2", "sphinx": "2"}

    @BLOG
    def test_each_groups_heading_links_its_own_page(self, app: SphinxTestApp) -> None:
        out = build(app)

        page = article(out, "blog/tag.html")
        for xref, href in [
            ("tag-python", "tag/python.html"),
            ("tag-sphinx", "tag/sphinx.html"),
        ]:
            start = page.text.index(f'id="{xref}"')
            heading = Page(page.text[start : page.text.index("</h2>", start)])
            assert hrefs(heading) == [href]

    @BLOG
    def test_a_group_with_no_posts_is_left_out(self, app: SphinxTestApp) -> None:
        out = build(app)

        nav = named_nav(article(out, "blog/author.html"), "Authors")
        assert len(hrefs(nav)) == 2


GERMAN = {
    "Previous and next post": "Voriger und nächster Beitrag",
    "Draft": "Entwurf",
}


@pytest.fixture
def german(app_params: object) -> Catalog:
    """Compile a German catalogue into the test site before Sphinx loads it."""
    catalogue = Catalog(locale="de")
    for key, value in GERMAN.items():
        catalogue.add(key, value)
    srcdir = Path(app_params.kwargs["srcdir"])  # type: ignore[attr-defined]
    folder = srcdir / "locale" / "de" / "LC_MESSAGES"
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "sphinx.mo").open("wb") as stream:
        write_mo(stream, catalogue)
    return catalogue


class TestTranslation:
    @pytest.mark.sphinx(
        "html",
        testroot="ablog",
        freshenv=True,
        confoverrides={"language": "de", "locale_dirs": ["locale"]},
    )
    def test_the_fixed_text_comes_from_the_sites_catalogue(
        self, german: Catalog, app: SphinxTestApp
    ) -> None:
        out = build(app)

        post = (out / "posts/second.html").read_text(encoding="utf-8")
        drafts = article(out, "blog/drafts.html")
        assert 'aria-label="Voriger und nächster Beitrag"' in post
        assert "Entwurf" in drafts.text[drafts.text.index("<li") :]
