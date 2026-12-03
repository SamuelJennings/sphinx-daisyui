"""The ``list`` and ``list-row`` directives, drawn as daisyUI's list.

A page lists rows, each laid out in columns::

    ```{list}
    :::{list-row}
    **sphinx-daisyui**

    A Sphinx theme drawn with daisyUI.

    {badge}`New`
    :::
    ```

Each top-level part of a row's content (a paragraph, a list, a block of code) is one
column of the row. The first takes the width the others leave.
"""

from docutils import nodes
from sphinx.application import Sphinx
from sphinx.util.docutils import SphinxDirective
from sphinx.writers.html5 import HTML5Translator

from .base import BODY_CLASS, ContainerDirective, open_tag, part_of, warn


class daisy_list(nodes.General, nodes.Element):
    """A list of rows."""


class list_row(nodes.General, nodes.Element):
    """One row of a list, holding its parts."""


class list_part(nodes.General, nodes.Element):
    """One part of a row, drawn as one of its columns."""


class ListDirective(ContainerDirective):
    """Draw the ``list-row`` directives inside it as one list."""

    part = list_row

    def container(self) -> nodes.Element:
        """Build the list node.

        Returns:
            The empty list.
        """
        return daisy_list()


class ListRowDirective(SphinxDirective):
    """One row of a list. Each top-level part of its content is one of its columns."""

    has_content = True

    def run(self) -> list[nodes.Node]:
        """Build the row from its content's parts.

        Returns:
            The row, or nothing when it has no content.
        """
        row = list_row()
        self.set_source_info(row)
        for child in self.parse_content_to_nodes():
            if not isinstance(child, nodes.comment):
                row += list_part("", child, grow=not row.children)
        if not row.children:
            warn(
                "the list-row is empty, so it is left out",
                (self.env.docname, self.lineno),
            )
            return []
        return [row]


def visit_list(translator: HTML5Translator, node: daisy_list) -> None:
    """Open the list.

    Args:
        translator: The HTML translator writing the page.
        node: The list.
    """
    open_tag(translator, node, "ul", "daisy-directive list")


def depart_list(translator: HTML5Translator, node: daisy_list) -> None:
    """Close the list.

    Args:
        translator: The HTML translator writing the page.
        node: The list.
    """
    translator.body.append("</ul>")


def visit_row(translator: HTML5Translator, node: list_row) -> None:
    """Open one row.

    Args:
        translator: The HTML translator writing the page.
        node: The row.
    """
    translator.body.append(translator.starttag(node, "li", suffix="", CLASS="list-row"))


def depart_row(translator: HTML5Translator, node: list_row) -> None:
    """Close one row.

    Args:
        translator: The HTML translator writing the page.
        node: The row.
    """
    translator.body.append("</li>")


def visit_part(translator: HTML5Translator, node: list_part) -> None:
    """Open one column of a row; the first grows to take the free width.

    Args:
        translator: The HTML translator writing the page.
        node: The part.
    """
    grow = " list-col-grow" if node["grow"] else ""
    translator.body.append(f'<div class="{BODY_CLASS}{grow}">')


def depart_part(translator: HTML5Translator, node: list_part) -> None:
    """Close one column of a row.

    Args:
        translator: The HTML translator writing the page.
        node: The part.
    """
    translator.body.append("</div>")


def register(app: Sphinx) -> None:
    """Register the list's directives and nodes.

    Args:
        app: The Sphinx application building the site.
    """
    part_of(list_row, daisy_list, ("list-row", "list"))
    app.add_node(daisy_list, html=(visit_list, depart_list))
    app.add_node(list_row, html=(visit_row, depart_row))
    app.add_node(list_part, html=(visit_part, depart_part))
    app.add_directive("list", ListDirective)
    app.add_directive("list-row", ListRowDirective)
