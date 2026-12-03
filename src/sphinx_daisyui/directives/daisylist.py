"""The ``list`` and ``list-row`` directives, drawn as daisyUI's list."""

from sphinx.application import Sphinx


def register(app: Sphinx) -> None:
    """Register the list's directives and nodes.

    Args:
        app: The Sphinx application building the site.
    """
