"""The ``badge`` role, drawn as daisyUI's badge."""

import html
import re
from pathlib import Path

import pytest
from sphinx.testing.util import SphinxTestApp

from sphinx_daisyui.directives.badge import badge

from .test_timeline import HOSTILE

SITE = pytest.mark.sphinx("html", testroot="directives", freshenv=True)


def badges(app: SphinxTestApp, name: str) -> list[str]:
    """Build the site and return the text of each badge in the page's badge sentence."""
    app.build()
    text = (Path(app.outdir) / name).read_text(encoding="utf-8")
    found = re.findall(
        r'<p>A sentence with <span class="badge">(.*?)</span> inside it\.</p>', text
    )
    assert all(HOSTILE not in shown for shown in found)
    return [html.unescape(shown) for shown in found]


@SITE
class TestBadge:
    def test_the_text_is_an_inline_badge_in_its_sentence(
        self, app: SphinxTestApp
    ) -> None:
        assert badges(app, "rst.html") == [f"New {HOSTILE}"]

    def test_the_myst_form_draws_the_same_badge(self, app: SphinxTestApp) -> None:
        assert badges(app, "myst.html") == [f"MyST badge {HOSTILE}"]


class TestEmptyBadge:
    def test_empty_text_draws_nothing(self) -> None:
        # The parser hands a role its text with each backslash escape marked by a null.
        assert badge("badge", ":badge:`\\ `", "\x00 ", 1, None) == ([], [])
