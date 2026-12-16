"""Index pages drawn in the sidebar as groups that open and close, not as links.

A page with pages listed below it in a toctree is an index page. By default its
sidebar entry is a link with a toggle beside it. A site can turn every index
page into a group with the ``sidebar_index_links`` option, and one page can
choose for itself with ``sidebar_link`` in its front matter. The page is still
built, and every other link to it still works.
"""

from typing import Any

from sphinx.builders import Builder

from .options import ThemeOptions

SIDEBAR_LINK = "sidebar_link"


def group_pages(builder: Builder, index_links: bool) -> frozenset[str]:
    """Name the index pages that the sidebar draws as groups.

    Args:
        builder: The HTML builder, whose environment holds the toctrees and
            each page's front matter.
        index_links: Whether index pages are links unless their front matter
            says otherwise: the ``sidebar_index_links`` option.

    Returns:
        The names of the pages drawn as groups.
    """
    env = builder.env
    root = env.config.root_doc
    groups = set()
    for docname, children in env.toctree_includes.items():
        if not children or docname == root:
            continue
        metadata = ThemeOptions(env.metadata.get(docname, {}))
        if not metadata.flag(SIDEBAR_LINK, index_links):
            groups.add(docname)
    return frozenset(groups)


def skip_groups(
    builder: Builder, pagename: str, context: dict[str, Any], groups: frozenset[str]
) -> None:
    """Take group pages out of a page's previous and next links and breadcrumbs.

    Previous and next lead past a group page to the page beyond it, so reading
    straight through never stops on one. A breadcrumb for a group names it
    without linking to it.

    Args:
        builder: The HTML builder, which holds the order of the pages.
        pagename: The page being rendered.
        context: The page's template context, changed in place.
        groups: The pages drawn as groups.
    """
    relations = getattr(builder, "relations", None) or {}
    if not groups or pagename not in relations:
        return
    for key, step in (("prev", 1), ("next", 2)):
        docname = relations[pagename][step]
        while docname in groups and docname in relations:
            docname = relations[docname][step]
        if docname is None:
            context[key] = None
        elif docname != relations[pagename][step]:
            title = builder.render_partial(  # type: ignore[attr-defined]
                builder.env.titles[docname]
            )["title"]
            context[key] = {
                "link": builder.get_relative_uri(pagename, docname),
                "title": title,
            }
    ancestors = []
    parent = relations[pagename][0]
    while parent and parent != builder.env.config.root_doc and parent in relations:
        ancestors.append(parent)
        parent = relations[parent][0]
    parents = context.get("parents") or []
    if len(parents) == len(ancestors):
        for crumb, docname in zip(parents, reversed(ancestors), strict=True):
            crumb["group"] = docname in groups
