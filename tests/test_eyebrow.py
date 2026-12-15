import posixpath
from typing import Any

import pytest
from sphinx.testing.util import SphinxTestApp

from sphinx_daisyui.eyebrow import Eyebrow, Eyebrows

PAGE = "guide/deep/page"


def option(value: Any) -> Any:
    """Set the option on a test, the test's id naming the value."""
    return pytest.param(
        value,
        marks=pytest.mark.sphinx(
            "html",
            testroot="eyebrow",
            freshenv=True,
            confoverrides={"html_theme_options": {"page_eyebrow": value}},
        ),
        id=repr(value),
    )


def eyebrows(app: SphinxTestApp, docname: str = PAGE, **metadata: Any) -> Eyebrows:
    app.build()
    app.env.metadata[docname] = dict(metadata)
    return Eyebrows(app.builder, docname)


class TestMode:
    @pytest.mark.sphinx("html", testroot="eyebrow", freshenv=True)
    def test_an_unset_option_draws_nothing(self, app: SphinxTestApp) -> None:
        assert eyebrows(app).eyebrow() is None

    @pytest.mark.parametrize("value", [option(""), option(False), option("False")])
    def test_an_off_value_draws_nothing(self, app: SphinxTestApp, value: Any) -> None:
        assert eyebrows(app).eyebrow() is None

    @pytest.mark.parametrize("value", [option("section"), option(" Section ")])
    def test_section_names_the_page_section_with_its_link(
        self, app: SphinxTestApp, value: str
    ) -> None:
        found = eyebrows(app).eyebrow()

        assert found is not None
        assert found.text == "Guide"
        assert posixpath.normpath(posixpath.join("guide/deep", found.href)) == (
            "guide/index.html"
        )

    @pytest.mark.parametrize("value", [option("section")])
    def test_a_page_in_no_section_draws_nothing(
        self, app: SphinxTestApp, value: str
    ) -> None:
        assert eyebrows(app, "orphan").eyebrow() is None

    @pytest.mark.parametrize("value", [option("sectoin"), option("off")])
    def test_an_unknown_word_draws_nothing(
        self, app: SphinxTestApp, value: str
    ) -> None:
        assert eyebrows(app).eyebrow() is None

    @pytest.mark.parametrize("value", [option("sectoin"), option("off")])
    def test_an_unknown_word_warns_once_naming_the_option(
        self, app: SphinxTestApp, value: str
    ) -> None:
        app.build()

        warnings = app.warning.getvalue().splitlines()
        assert len(warnings) == 1
        assert "page_eyebrow" in warnings[0]
        assert "section" in warnings[0]

    @pytest.mark.parametrize("value", [option(""), option("section")])
    def test_a_known_value_builds_without_a_warning(
        self, app: SphinxTestApp, value: str
    ) -> None:
        app.build()

        assert app.warning.getvalue() == ""


class TestMetadata:
    @pytest.mark.sphinx("html", testroot="eyebrow", freshenv=True)
    def test_text_is_the_eyebrow_without_a_link(self, app: SphinxTestApp) -> None:
        found = eyebrows(app, eyebrow='Fish & <Chips> "quoted"').eyebrow()

        assert found == Eyebrow(text='Fish & <Chips> "quoted"', href="")

    @pytest.mark.sphinx("html", testroot="eyebrow", freshenv=True)
    @pytest.mark.parametrize(
        "value",
        ["false", "False", "FALSE", "null", "NULL", "", "  ", None, False],
    )
    def test_an_off_word_or_an_empty_value_is_none(
        self, app: SphinxTestApp, value: Any
    ) -> None:
        assert eyebrows(app, eyebrow=value).eyebrow() is None

    @pytest.mark.parametrize("value", [option("section")])
    @pytest.mark.parametrize("off", ["False", "null", ""])
    def test_an_off_value_beats_the_section(
        self, app: SphinxTestApp, value: str, off: str
    ) -> None:
        assert eyebrows(app, eyebrow=off).eyebrow() is None

    @pytest.mark.parametrize("value", [option("section")])
    def test_text_beats_the_section(self, app: SphinxTestApp, value: str) -> None:
        found = eyebrows(app, eyebrow="Series").eyebrow()

        assert found == Eyebrow(text="Series", href="")

    @pytest.mark.sphinx("html", testroot="eyebrow", freshenv=True)
    @pytest.mark.parametrize("word", ["No", "None", "off", "0"])
    def test_a_word_that_only_looks_like_off_is_the_text(
        self, app: SphinxTestApp, word: str
    ) -> None:
        assert eyebrows(app, eyebrow=word).eyebrow() == Eyebrow(text=word, href="")
