"""The eyebrow: a short line above a page's title naming what the page belongs to.

Three places can supply it, the first that has one wins:

1. ``eyebrow`` in the page's front matter. ``eyebrow: false`` turns it off on that page.
2. With ABlog loaded, a post's first category, unless ``daisyui_ablog_eyebrow = False``
   in ``conf.py``. This belongs to the ABlog integration, not the theme options.
3. The ``page_eyebrow`` theme option: ``"section"`` uses the top-level entry of the site
   navigation the page sits under; empty (the default) or false draws none.
"""

from dataclasses import dataclass
from typing import Any

from sphinx.builders import Builder
from sphinx.environment.adapters.toctree import _get_toctree_ancestors

OFF = {"", "false", "no", "none", "off"}


@dataclass(frozen=True)
class Eyebrow:
    """What the eyebrow says, and the page it links to, if any."""

    text: str
    docname: str | None = None
    source: str = "page"


def from_category(builder: Builder, docname: str) -> Eyebrow | None:
    """The first category of the ABlog post written on this page."""
    if "ablog" not in builder.app.extensions or not builder.config.daisyui_ablog_eyebrow:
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
    found = from_category(builder, docname)
    if found is not None:
        return found
    option = str(getattr(builder, "globalcontext", {}).get("theme_page_eyebrow", "")).strip().lower()
    if option == "section":
        return from_section(builder, docname)
    return None
