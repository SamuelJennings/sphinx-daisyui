import shutil
import subprocess
import sys
from collections.abc import Callable
from importlib.metadata import version
from pathlib import Path
from typing import Any

import pytest
from markupsafe import Markup
from sphinx.testing.util import SphinxTestApp
from sphinx.util.docutils import docutils_namespace

from sphinx_daisyui.events import is_index_page
from sphinx_daisyui.links import SourceLinks
from sphinx_daisyui.navigation import SiteNavigation

BAD_CODE = "xHh LpR lff"
LATE = 900  # after the theme's own handler, which runs at the default 500


@pytest.fixture
def contexts(app: SphinxTestApp) -> dict[str, dict[str, Any]]:
    """Collect each page's template context as the build produces it."""
    seen: dict[str, dict[str, Any]] = {}

    def collect(
        app: SphinxTestApp,
        pagename: str,
        templatename: str,
        context: dict[str, Any],
        doctree: object,
    ) -> None:
        seen[pagename] = context

    app.connect("html-page-context", collect, priority=LATE)
    return seen


class TestCheckLayout:
    @pytest.mark.sphinx("html", testroot="basic", srcdir="layout-stopped")
    def test_a_wrong_code_stops_the_build_with_one_error(
        self, app: SphinxTestApp
    ) -> None:
        # A SystemExit raised while the application is constructed skips the
        # fixture's cleanup and leaks Sphinx's global state into later tests, so
        # the wrong code is set on a finished set-up and the event fired again.
        app.config.html_theme_options = {"layout": BAD_CODE}

        with pytest.raises(SystemExit) as stop:
            app.events.emit("builder-inited")

        errors = app.warning.getvalue().splitlines()
        assert stop.value.code == 2
        assert len(errors) == 1
        assert "ERROR" in errors[0]
        assert "layout" in errors[0]
        assert repr(BAD_CODE) in errors[0]
        assert not (app.outdir / "index.html").exists()

    @pytest.mark.parametrize("value", [5, ["hHh", "LpR", "lff"]])
    @pytest.mark.sphinx("html", testroot="basic", srcdir="layout-not-text")
    def test_a_value_that_is_not_text_is_quoted_as_written(
        self, app: SphinxTestApp, value: object
    ) -> None:
        app.config.html_theme_options = {"layout": value}

        with pytest.raises(SystemExit):
            app.events.emit("builder-inited")

        assert f"'layout' is {value!r}," in app.warning.getvalue()

    @pytest.mark.sphinx(
        "html",
        testroot="basic",
        confoverrides={"html_theme_options": {"layout": "lHh lpr fFf"}},
    )
    def test_a_valid_code_other_than_the_default_builds_cleanly(
        self, app: SphinxTestApp
    ) -> None:
        app.build()

        assert app.warning.getvalue() == ""
        assert (app.outdir / "index.html").exists()

    @pytest.mark.sphinx(
        "html",
        testroot="basic",
        confoverrides={
            "html_theme": "basic",
            "html_theme_options": {"layout": BAD_CODE},
        },
    )
    def test_another_theme_is_not_checked(self, app: SphinxTestApp) -> None:
        app.build()

        assert (app.outdir / "index.html").exists()

    def test_the_command_line_shows_the_message_without_a_traceback(
        self, tmp_path: Path, rootdir: Path
    ) -> None:
        source = tmp_path / "source"
        shutil.copytree(rootdir / "test-basic", source)
        (source / "conf.py").write_text(
            'project = "Basic"\n'
            'html_theme = "daisyui"\n'
            f'html_theme_options = {{"layout": "{BAD_CODE}"}}\n',
            encoding="utf-8",
        )
        command = [sys.executable, "-m", "sphinx", "-b", "html"]

        result = subprocess.run(  # noqa: S603
            [*command, str(source), str(tmp_path / "out")],
            capture_output=True,
            text=True,
            check=False,
        )

        output = result.stdout + result.stderr
        assert result.returncode == 2
        assert "Traceback" not in output
        assert "layout" in output
        assert repr(BAD_CODE) in output
        assert not (tmp_path / "out" / "index.html").exists()


class TestPageContext:
    @pytest.mark.sphinx("html", testroot="basic", freshenv=True)
    def test_the_default_components_are_listed_as_template_names(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        daisy = contexts["index"]["daisy"]
        assert daisy["navbar_start"] == ["navbar-logo.html"]
        assert daisy["footer_start"] == ["copyright.html", "sphinx-version.html"]
        assert daisy["footer_end"] == ["theme-version.html"]
        assert daisy["secondary_sidebar_items"] == ["page-toc.html"]
        assert "secondary" not in daisy
        assert daisy["navbar_center"] == []

    @pytest.mark.sphinx(
        "html",
        testroot="basic",
        freshenv=True,
        confoverrides={
            "html_theme_options": {
                "navbar_end": ["search-button-field", "theme-switcher.html"],
                "footer_center": ["copyright", "sphinx-version.html"],
            }
        },
    )
    def test_a_site_sets_components_as_a_list(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        daisy = contexts["index"]["daisy"]
        assert daisy["navbar_end"] == [
            "search-button-field.html",
            "theme-switcher.html",
        ]
        assert daisy["footer_center"] == ["copyright.html", "sphinx-version.html"]

    @pytest.mark.sphinx("html", testroot="basic", freshenv=True)
    def test_the_layout_is_read_from_the_options(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        assert contexts["index"]["daisy"]["layout"].code == "hHh LpR lff"

    @pytest.mark.sphinx("html", testroot="basic", freshenv=True)
    def test_the_icon_function_returns_markup(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        svg = contexts["index"]["daisy"]["icon"]("search", "size-4")

        assert isinstance(svg, Markup)
        assert svg.startswith('<svg class="size-4"')

    @pytest.mark.sphinx("html", testroot="basic", freshenv=True)
    def test_the_version_and_repository_come_from_the_package_metadata(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        daisy = contexts["index"]["daisy"]
        assert daisy["version"] == version("sphinx-daisyui")
        assert daisy["repository"] == "https://github.com/SamuelJennings/sphinx-daisyui"

    @pytest.mark.sphinx(
        "html",
        testroot="basic",
        freshenv=True,
        confoverrides={"html_theme": "basic"},
    )
    def test_another_theme_gets_no_context(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        assert "daisy" not in contexts["index"]


class TestSiteMenu:
    @staticmethod
    def counting(original: Callable[..., Any], built: list[str]) -> Callable[..., Any]:
        """Wrap a menu builder so each call is recorded, and still draws."""

        def counted(site: SiteNavigation, *args: Any) -> Any:
            built.append(original.__name__)
            return original(site, *args)

        return counted

    def count_builds(self, monkeypatch: pytest.MonkeyPatch) -> list[str]:
        """Record each time the site's menu is drawn, and still draw it."""
        built: list[str] = []
        for name in ("menu", "section_menu"):
            original = getattr(SiteNavigation, name)
            monkeypatch.setattr(SiteNavigation, name, self.counting(original, built))
        return built

    @pytest.mark.sphinx(
        "html",
        testroot="basic",
        freshenv=True,
        confoverrides={"html_sidebars": {"**": ["searchbox.html"]}},
    )
    def test_no_menu_is_drawn_when_no_template_prints_it(
        self, app: SphinxTestApp, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        built = self.count_builds(monkeypatch)

        app.build()

        assert built == []

    @pytest.mark.sphinx("html", testroot="basic", freshenv=True)
    def test_the_menu_is_drawn_when_a_template_prints_it(
        self, app: SphinxTestApp, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        built = self.count_builds(monkeypatch)

        app.build()

        assert built

    @pytest.mark.sphinx("html", testroot="basic", freshenv=True)
    def test_printing_the_menu_draws_it_once(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        menu = contexts["index"]["daisy"]["navigation"]
        assert str(menu) == menu.__html__()
        assert menu.markup is menu.markup


class TestSecondarySidebar:
    @pytest.mark.parametrize(
        ("items", "page", "expected"),
        [
            ({"**": ["first"], "index": []}, "second", ["first.html"]),
            ({"**": ["first"], "index": []}, "index", []),
            ({"index": [], "**": ["first"]}, "index", []),
            ({"f*": ["one"], "fi*": ["two"]}, "first", ["one.html"]),
            ({"first": ["one"], "f*": ["two"]}, "first", ["one.html"]),
            ({"s*": ["one"]}, "first", []),
            (["one", "two.html"], "first", ["one.html", "two.html"]),
        ],
    )
    def test_a_dictionary_picks_the_components_as_sphinx_picks_a_sidebar(
        self, tmp_path: Path, rootdir: Path, items: Any, page: str, expected: list[str]
    ) -> None:
        shutil.copytree(rootdir / "test-pages", tmp_path / "source")
        with docutils_namespace():
            app = SphinxTestApp(
                "html",
                srcdir=tmp_path / "source",
                confoverrides={
                    "html_theme_options": {"secondary_sidebar_items": items}
                },
            )
            seen: dict[str, list[str]] = {}
            app.connect(
                "html-page-context",
                lambda app, name, tpl, ctx, tree: seen.__setitem__(
                    name, ctx["daisy"]["secondary_sidebar_items"]
                ),
                priority=LATE,
            )
            app.build()

        assert seen[page] == expected

    @pytest.mark.sphinx("html", testroot="no-secondary", freshenv=True)
    def test_a_page_can_remove_its_secondary_sidebar(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        assert contexts["bare"]["daisy"]["secondary_sidebar_items"] == []
        assert contexts["plain"]["daisy"]["secondary_sidebar_items"] == [
            "page-toc.html"
        ]
        assert app.warning.getvalue() == ""


class TestSourceContext:
    OPTIONS = {
        "source_repository": "https://github.com/owner/project",
        "top_of_page_buttons": ["view", "edit"],
    }

    @pytest.mark.sphinx(
        "html",
        testroot="links",
        freshenv=True,
        confoverrides={"html_theme_options": OPTIONS},
    )
    def test_a_page_gets_its_addresses_and_the_buttons_to_draw(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        daisy = contexts["index"]["daisy"]
        assert daisy["sources"].edit.endswith("/edit/main/index.rst")
        assert daisy["top_buttons"] == ["view", "edit"]

    @pytest.mark.sphinx(
        "html",
        testroot="links",
        freshenv=True,
        confoverrides={"html_theme_options": OPTIONS},
    )
    def test_the_search_page_has_no_addresses_and_no_buttons(
        self, app: SphinxTestApp, contexts: dict[str, dict[str, Any]]
    ) -> None:
        app.build()

        daisy = contexts["search"]["daisy"]
        assert daisy["sources"] == SourceLinks("", "", "")
        assert daisy["top_buttons"] == []

    @pytest.mark.sphinx(
        "html",
        testroot="indexes",
        freshenv=True,
        confoverrides={"html_theme_options": OPTIONS},
    )
    def test_every_index_page_has_no_source_suffix_and_so_no_addresses(
        self, app: SphinxTestApp
    ) -> None:
        index_pages: dict[str, tuple[object, SourceLinks]] = {}

        def collect(
            app: SphinxTestApp,
            pagename: str,
            templatename: str,
            context: dict[str, Any],
            doctree: object,
        ) -> None:
            if is_index_page(templatename):
                index_pages[pagename] = (
                    context.get("page_source_suffix"),
                    context["daisy"]["sources"],
                )

        app.connect("html-page-context", collect, priority=LATE)
        app.build()

        assert {"search", "genindex", "py-modindex", "genindex-F"} <= set(index_pages)
        for name, (suffix, sources) in index_pages.items():
            assert not suffix, name
            assert sources == SourceLinks("", "", ""), name
