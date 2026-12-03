"""The ``badge`` role, drawn as daisyUI's badge."""

from sphinx.application import Sphinx


def register(app: Sphinx) -> None:
    """Register the badge role.

    Args:
        app: The Sphinx application building the site.
    """
