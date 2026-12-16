"""The theme's event handlers: the layout check and the page context."""

from functools import partial
from importlib.metadata import metadata, version
from typing import Any

from markupsafe import Markup
from sphinx.application import Sphinx
from sphinx.builders.html import StandaloneHTMLBuilder
from sphinx.util import logging
from sphinx.util.matching import patmatch
from sphinxcontrib.serializinghtml import SerializingHTMLBuilder

from .brand import Brand
from .groups import group_pages, skip_groups
from .icons import ICONS
from .layout import LayoutCodeError
from .links import IconLinks, SourceLinks
from .modes import Modes
from .navigation import HeaderLinks, LazyMenu, PageContents, SiteNavigation
from .options import ThemeOptions, component_names
from .search import SearchSettings
from .versions import VersionSwitcher

LOGGER = logging.getLogger(__name__)
VERSION = version("sphinx-daisyui")
NAVBAR_NAV = "navbar-nav.html"
SECTIONS_MENU = "sections-menu.html"
EVERY_LEVEL = 1000
REMOVE_SECONDARY = "html_theme.sidebar_secondary.remove"
NAVBAR_ALIGNMENTS = ("content", "left", "right")
HIDE_PAGE_HEADING = "html_theme.hide_page_heading"
COMPONENT_OPTIONS = (
    "navbar_start",
    "navbar_center",
    "navbar_end",
    "navbar_persistent",
    "article_header_start",
    "article_header_end",
    "article_footer_items",
    "content_footer_items",
    "primary_sidebar_end",
    "secondary_sidebar_items",
    "footer_start",
    "footer_center",
    "footer_end",
)


def project_url(label: str) -> str:
    """Find one of the package's project URLs by its label.

    Args:
        label: The label the URL has under ``[project.urls]``.

    Returns:
        The URL, or an empty string when the package has none by that label.
    """
    for entry in metadata("sphinx-daisyui").get_all("Project-URL") or []:
        name, _, url = entry.partition(", ")
        if name.lower() == label:
            return str(url)
    return ""


REPOSITORY = project_url("repository")


def check_layout(app: Sphinx) -> None:
    """Stop the build, with the reason alone, when the layout code is wrong.

    Sphinx prints a crash report with a traceback for every exception that
    leaves a build, and ``SystemExit`` is the one it lets through.

    Args:
        app: The Sphinx application building the site.

    Raises:
        SystemExit: With code 2, after logging the error, when the layout code
            is wrong.
    """
    builder = app.builder
    if not isinstance(builder, StandaloneHTMLBuilder):
        return
    if app.config.html_theme != "daisyui":
        return
    options = ThemeOptions(builder.theme.get_options(app.config.html_theme_options))
    try:
        options.layout()
    except LayoutCodeError as error:
        LOGGER.error(str(error))  # noqa: TRY400
        raise SystemExit(2) from None


def secondary_items(options: ThemeOptions, pagename: str) -> list[str]:
    """Pick the secondary sidebar's components for a page.

    The option is a list, or a dictionary of page name patterns to lists, read
    as Sphinx reads ``html_sidebars``: a pattern without a wildcard wins over
    one with, and otherwise the first matching pattern wins.

    Args:
        options: The theme options.
        pagename: The page being rendered.

    Returns:
        The template names, empty when no pattern matches.
    """
    value = options.values.get("secondary_sidebar_items")
    if not isinstance(value, dict):
        return options.components("secondary_sidebar_items")
    matched: str | None = None
    chosen: object = []
    for pattern, items in value.items():
        if not patmatch(pagename, pattern):
            continue
        if matched is not None and any(c in pattern for c in "*?["):
            continue
        matched, chosen = pattern, items
    return component_names(chosen)


def in_a_sidebar(names: list[str]) -> list[str]:
    """Swap the header's links for their menu form where a sidebar draws them.

    Args:
        names: The template names of a sidebar's components.

    Returns:
        The names, with ``navbar-nav.html`` replaced by the menu that runs down
        a sidebar.
    """
    return [SECTIONS_MENU if name == NAVBAR_NAV else name for name in names]


def is_index_page(templatename: str) -> bool:
    """Tell whether Sphinx renders a page with one of its index templates.

    Args:
        templatename: The template rendering the page.

    Returns:
        Whether the page is the search page, a domain index or a general index,
        whole or split.
    """
    return templatename in ("search.html", "domainindex.html") or (
        templatename.startswith("genindex")
    )


def without_pygments_stylesheet(context: dict[str, Any]) -> None:
    """Take Sphinx's Pygments stylesheet out of a page's stylesheets.

    Args:
        context: The page's template context, changed in place.
    """
    context["css_files"] = [
        sheet
        for sheet in context.get("css_files", [])
        if not str(getattr(sheet, "filename", sheet)).endswith("pygments.css")
    ]


def add_page_context(
    app: Sphinx,
    pagename: str,
    templatename: str,
    context: dict[str, Any],
    doctree: object,
) -> None:
    """Give the templates the ``daisy`` context they all read.

    Args:
        app: The Sphinx application building the site.
        pagename: The page being rendered.
        templatename: The template rendering it.
        context: The page's template context, changed in place.
        doctree: The page's document tree, which this does not read.
    """
    if app.config.html_theme != "daisyui":
        return
    without_pygments_stylesheet(context)
    # The JSON and pickle builders render no template and write the context out,
    # which the objects below cannot be.
    if isinstance(app.builder, SerializingHTMLBuilder):
        return
    options = ThemeOptions.from_context(context)
    announcement = options.text("announcement").strip()
    is_url = announcement.startswith(("http://", "https://"))
    index_page = is_index_page(templatename)
    groups = group_pages(app.builder, options.flag("sidebar_index_links", True))
    skip_groups(app.builder, pagename, context, groups)
    site = SiteNavigation(
        app.env,
        pagename,
        app.builder,
        maxdepth=options.number("navigation_depth", 4) or EVERY_LEVEL,
        collapse=options.flag("collapse_navigation"),
        includehidden=options.flag("sidebar_includehidden", True),
        groups=groups,
    )
    show_nav_level = options.number("show_nav_level", 1)
    sectioned = NAVBAR_NAV in options.components("navbar_center")
    sidebars = component_names(context.get("sidebars"))
    secondary = secondary_items(options, pagename)
    placed = (
        NAVBAR_NAV in sidebars
        or NAVBAR_NAV in secondary
        or any(NAVBAR_NAV in options.components(n) for n in COMPONENT_OPTIONS)
    )
    align = options.text("navbar_align", "content")
    context["daisy"] = {
        "layout": options.layout(),
        "brand": Brand.from_options(options, context),
        "modes": Modes.from_options(options),
        "search": SearchSettings.from_options(options),
        "switcher": VersionSwitcher.from_options(options),
        "icon": ICONS.svg,
        "icon_links": IconLinks.from_options(options, context["pathto"]),
        "icon_links_label": options.text("icon_links_label"),
        "version": VERSION,
        "repository": REPOSITORY,
        **{name: options.components(name) for name in COMPONENT_OPTIONS},
        "sidebars": in_a_sidebar(sidebars),
        "primary_sidebar_end": in_a_sidebar(options.components("primary_sidebar_end")),
        "secondary_sidebar_items": in_a_sidebar(secondary),
        "show_prev_next": options.flag("show_prev_next", True),
        "back_to_top": options.flag("back_to_top_button", True),
        "sticky_banners": options.flag("sticky_banners"),
        "announcement": "" if is_url else Markup(announcement),  # noqa: S704
        "announcement_url": announcement if is_url else "",
        "sectioned": sectioned,
        "navigation": LazyMenu(
            partial(site.section_menu if sectioned else site.menu, show_nav_level)
        ),
        "header": (
            HeaderLinks(
                site.top_level(),
                options.records("external_links"),
                options.number("header_links_before_dropdown", 5),
                options.text("header_dropdown_text"),
            )
            if placed
            else None
        ),
        "navbar_align": align if align in NAVBAR_ALIGNMENTS else "content",
        "hide_page_heading": ThemeOptions(context.get("meta") or {}).flag(
            HIDE_PAGE_HEADING
        ),
    }
    show_toc_level = options.number("show_toc_level", 2)
    contents = PageContents(app.env, pagename, app.builder)
    context["daisy"].update(
        page_toc=Markup() if index_page else contents.markup(show_toc_level),
        page_toc_count=0 if index_page else contents.count,
        show_toc_level=show_toc_level,
    )
    sources = SourceLinks.from_options(options, context)
    context["daisy"].update(
        sources=sources,
        top_buttons=sources.buttons(options.names("top_of_page_buttons")),
    )
    if index_page or ThemeOptions(context.get("meta") or {}).flag(REMOVE_SECONDARY):
        context["daisy"]["secondary_sidebar_items"] = []
