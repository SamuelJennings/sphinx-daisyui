"""The eyebrow: a short line above a page's title naming what the page belongs to.

A page sets its own with ``eyebrow`` in its front matter (a field at the top of a
reStructuredText page). Without one, the ``page_eyebrow`` theme option can fill it in:
``category`` uses an ABlog post's first category, ``section`` the top-level entry of
the site navigation the page sits under. Both may be given, tried in that order.
``eyebrow: false`` on a page turns it off there.
"""

from dataclasses import dataclass
from typing import Any

from sphinx.builders import Builder
from sphinx.environment.adapters.toctree import _get_toctree_ancestors

SOURCES = ("category", "section")
OFF = {"", "false", "no", "none", "off"}


@dataclass(frozen=True)
class Eyebrow:
    """What the eyebrow says, and the page it links to, if any."""

    text: str
    docname: str | None = None
    source: str = "page"


def sources(value: object) -> list[str]:
    """Read the ``page_eyebrow`` option into the sources it names, in order."""
    if isinstance(value, str):
        names = [part.strip() for part in value.split(",")]
    elif isinstance(value, (list, tuple)):
        names = [str(part).strip() for part in value]
    else:
        names = []
    return [name for name in names if name in SOURCES]


def from_category(builder: Builder, docname: str) -> Eyebrow | None:
    """The first category of the ABlog post written on this page."""
    if "ablog" not in builder.app.extensions:
        return None
    from ablog.blog import Blog

    blog = Blog(builder.app)
    if docname not in blog:
        return None
    categories = getattr(blog[docname], "category", None) or []
    if not categories:
        return None
    first = categories[0]
    return Eyebrow(str(first.name), first.docname, "category")


def from_section(builder: Builder, docname: str) -> Eyebrow | None:
    """The top-level entry of the site navigation this page sits under.

    The site's front page and the top-level pages themselves get none: the line would
    only repeat the page's own title.
    """
    env = builder.env
    root = builder.config.root_doc
    ancestors = [doc for doc in _get_toctree_ancestors(env.toctree_includes, docname) if doc != root]
    if not ancestors or ancestors[-1] == docname:
        return None
    top = ancestors[-1]
    title = env.titles.get(top)
    if title is None:
        return None
    return Eyebrow(title.astext(), top, "section")


def page_eyebrow(builder: Builder, docname: str) -> Eyebrow | None:
    """The eyebrow to draw above this page's title, or None."""
    metadata: dict[str, Any] = builder.env.metadata.get(docname, {})
    if "eyebrow" in metadata:
        value = metadata["eyebrow"]
        text = "" if value is False or value is None else str(value).strip()
        return None if text.lower() in OFF else Eyebrow(text)
    option = getattr(builder, "globalcontext", {}).get("theme_page_eyebrow", "")
    for source in sources(option):
        found = from_category(builder, docname) if source == "category" else from_section(builder, docname)
        if found is not None:
            return found
    return None
