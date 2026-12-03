"""The ``badge`` role, drawn as daisyUI's badge inside a line of text.

``{badge}`New``` in MyST, or ``:badge:`New``` in reStructuredText.
"""

from typing import Any

from docutils import nodes, utils
from sphinx.application import Sphinx

__all__ = ["register"]


def badge(
    name: str,
    rawtext: str,
    text: str,
    lineno: int,
    inliner: Any,
    options: dict[str, Any] | None = None,
    content: list[str] | None = None,
) -> tuple[list[nodes.Node], list[nodes.system_message]]:
    """Draw the role's text as a badge; draw nothing when it is empty.

    Args:
        name: The role's name as written.
        rawtext: The whole role as written.
        text: The role's text.
        lineno: The line it is on.
        inliner: The parser's inline state.
        options: The role's options.
        content: The role's content.

    Returns:
        The badge, or nothing, and no messages.
    """
    shown = utils.unescape(text).strip()
    if not shown:
        return [], []
    return [nodes.inline(rawtext, shown, classes=["badge"])], []


def register(app: Sphinx) -> None:
    """Register the badge role.

    Args:
        app: The Sphinx application building the site.
    """
    app.add_role("badge", badge)
