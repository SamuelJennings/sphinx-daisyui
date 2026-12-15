"""The eyebrow: a short line above a page's title naming what it belongs to."""

from dataclasses import dataclass

from sphinx.application import Sphinx
from sphinx.builders import Builder
from sphinx.builders.html import StandaloneHTMLBuilder
from sphinx.util import logging

from .navigation import SiteNavigation
from .options import FALSE_WORDS, ThemeOptions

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
    """

    text: str
    href: str


class Eyebrows:
    """Works out the eyebrow of one page.

    Args:
        builder: The HTML builder building the page.
        docname: The page's name.
    """

    def __init__(self, builder: Builder, docname: str) -> None:
        self.builder = builder
        self.docname = docname

    def mode(self) -> str:
        """Read the ``page_eyebrow`` theme option.

        Returns:
            The option in lower case, empty for none; ``"false"`` is empty.
        """
        theme = getattr(self.builder, "theme", None)
        if theme is None:
            return ""
        values = theme.get_options(self.builder.config.html_theme_options)
        word = ThemeOptions(values).text("page_eyebrow").strip().lower()
        return "" if word in FALSE_WORDS else word

    def eyebrow(self) -> Eyebrow | None:
        """Give the eyebrow of the page.

        The page's own ``eyebrow`` metadata comes first. Both parsers hand it
        over as text, so ``false``, ``null`` and an empty value turn the eyebrow
        off. Otherwise the section is named when the option says so.

        Returns:
            The eyebrow, with a link only when it names the section, or ``None``.
        """
        metadata = self.builder.env.metadata.get(self.docname, {})
        if "eyebrow" in metadata:
            value = metadata["eyebrow"]
            text = "" if value is None else str(value).strip()
            if text.lower() in METADATA_OFF_WORDS or text == "":
                return None
            return Eyebrow(text=text, href="")
        if self.mode() == SECTION:
            return self.section()
        return None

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
    word = Eyebrows(builder, "").mode()
    if word and word != SECTION:
        LOGGER.warning(
            "The theme option page_eyebrow is %r. Use %s, or leave it empty for "
            "no eyebrow.",
            word,
            SECTION,
            type="daisyui",
            subtype="eyebrow",
        )
