"""The eyebrow: a short line above a page's title naming what it belongs to."""

from collections.abc import Mapping
from dataclasses import dataclass
from importlib import import_module
from typing import Any

from sphinx.application import Sphinx
from sphinx.builders import Builder
from sphinx.builders.html import StandaloneHTMLBuilder
from sphinx.util import logging

from .navigation import SiteNavigation
from .options import ThemeOptions

LOGGER = logging.getLogger(__name__)
SECTION = "section"
# MyST hands an empty front-matter value over as the text "null".
METADATA_OFF_WORDS = {"false", "null"}


@dataclass(frozen=True)
class Eyebrow:
    """What an eyebrow says and where it leads.

    Attributes:
        text: The words above the title.
        href: The address the words link to, empty for no link.
        lang: The language of the words, empty for the page's own.
    """

    text: str
    href: str
    lang: str = ""


class Eyebrows:
    """Works out the eyebrow of one page.

    Args:
        builder: The HTML builder building the page.
        docname: The page's name.
    """

    def __init__(self, builder: Builder, docname: str) -> None:
        self.builder = builder
        self.docname = docname

    @staticmethod
    def read_mode(values: Mapping[str, Any]) -> str:
        """Read the ``page_eyebrow`` theme option from a set of option values.

        Args:
            values: The theme's option values by name.

        Returns:
            The option in lower case, empty for none; ``"false"`` is empty.
        """
        word = ThemeOptions(values).text("page_eyebrow").strip().lower()
        return "" if word == "false" else word

    def mode(self) -> str:
        """Read the page's ``page_eyebrow`` option from the template context.

        Returns:
            The option in lower case, empty for none.
        """
        return self.read_mode(
            ThemeOptions.from_context(getattr(self.builder, "globalcontext", {})).values
        )

    def eyebrow(self) -> Eyebrow | None:
        """Give the eyebrow of the page.

        The page's own ``eyebrow`` metadata comes first, in the language
        ``eyebrow-lang`` names when it is set. Both parsers hand it over as text,
        so ``false``, ``null`` and an empty value turn the eyebrow off. Next
        comes the first category of an ABlog post, unless
        ``daisyui_ablog_eyebrow`` is off. Otherwise the section is named when the
        option says so.

        Returns:
            The eyebrow, with a link only when it names the section, or ``None``.
        """
        metadata = self.builder.env.metadata.get(self.docname, {})
        if "eyebrow" in metadata:
            value = metadata["eyebrow"]
            text = "" if value is None else str(value).strip()
            if text.lower() in METADATA_OFF_WORDS or text == "":
                return None
            lang = str(metadata.get("eyebrow-lang") or "").strip()
            return Eyebrow(text=text, href="", lang=lang)
        category = self.category()
        if category is not None:
            return category
        if self.mode() == SECTION:
            return self.section()
        return None

    def category(self) -> Eyebrow | None:
        """Name the first category of the ABlog post written on the page.

        Returns:
            The category's name and address, or ``None`` when ABlog is not
            loaded, the site turned this off, or the page is no post with a category.
        """
        app = self.builder.app
        if "ablog" not in app.extensions or not app.config.daisyui_ablog_eyebrow:
            return None
        # ABlog is the site's own extension, never a requirement of this package, so
        # it is imported by name and only once the site has loaded it.
        blog = import_module("ablog.blog").Blog(app)
        if self.docname not in blog:
            return None
        categories = blog[self.docname].category
        if not categories:
            return None
        first = categories[0]
        return Eyebrow(
            text=first.name,
            href=self.builder.get_relative_uri(self.docname, first.docname),
        )

    def section(self) -> Eyebrow | None:
        """Name the top-level section the page belongs to.

        Returns:
            The section's name and address, or ``None`` when the page is in none.
        """
        link = SiteNavigation(
            self.builder.env,
            self.docname,
            self.builder,
            maxdepth=1,
            collapse=False,
            includehidden=True,
        ).section()
        if link is None:
            return None
        return Eyebrow(text=link.title, href=link.href)


def check_eyebrow(app: Sphinx) -> None:
    """Warn once when the eyebrow option is not one of its values.

    Args:
        app: The Sphinx application building the site.
    """
    builder = app.builder
    if not isinstance(builder, StandaloneHTMLBuilder):
        return
    if app.config.html_theme != "daisyui":
        return
    values = builder.theme.get_options(app.config.html_theme_options)
    word = Eyebrows.read_mode(values)
    if word and word != SECTION:
        LOGGER.warning(
            "The theme option page_eyebrow is %r. Use %s, or leave it empty for "
            "no eyebrow.",
            word,
            SECTION,
            type="daisyui",
            subtype="eyebrow",
        )
