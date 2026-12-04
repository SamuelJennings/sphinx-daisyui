"""Directives and roles that draw daisyUI's own components in a page.

Each module draws one component of the catalogue and has a ``register`` function.
Adding a component is one module and one entry in ``DIRECTIVES``.
"""

from sphinx.application import Sphinx

from . import badge, base, daisylist, timeline

__all__ = ["DIRECTIVES", "setup"]

DIRECTIVES = (timeline, daisylist, badge)


def setup(app: Sphinx) -> None:
    """Register every component directive and the rules they share.

    Args:
        app: The Sphinx application building the site.
    """
    base.setup(app)
    for module in DIRECTIVES:
        module.register(app)
