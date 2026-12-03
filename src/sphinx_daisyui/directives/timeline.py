"""The ``timeline`` and ``timeline-item`` directives, drawn as daisyUI's timeline.

A page lists events in order::

    ```{timeline}
    :::{timeline-item} PhD, Geophysics
    :date: 2017 to 2021
    :place: University of Adelaide

    What the thesis was about.
    :::
    ```

Each item has a title, an optional date, place and badge, an optional ``:name:``
that other pages link to, and a body of ordinary content.
The items alternate sides of the line on a wide screen. With ``:compact:`` they all
sit on one side, and on a narrow screen they always do.
"""

from typing import Any, ClassVar, cast

from docutils import nodes
from docutils.parsers.rst import directives
from markupsafe import escape
from sphinx.application import Sphinx
from sphinx.domains.std import StandardDomain
from sphinx.util.docutils import SphinxDirective
from sphinx.writers.html5 import HTML5Translator

from .base import BODY_CLASS, ContainerDirective, open_tag, part_of

__all__ = ["register"]

DOT = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor"'
    ' class="h-5 w-5 text-primary" aria-hidden="true"><circle cx="10" cy="10" r="6"/>'
    "</svg>"
)
LINE = '<hr aria-hidden="true">'
BADGE_CLASSES = "badge badge-accent badge-sm align-middle"
FIGTYPE = "timeline-item"


class timeline(nodes.General, nodes.Element):
    """A list of events along a line."""


class timeline_item(nodes.General, nodes.Element):
    """One event on a timeline: its date, title, place and body."""


def title_of(node: nodes.Node) -> str:
    """Give an item's title, the text a link to its ``:name:`` shows.

    Args:
        node: The item.

    Returns:
        Its title.
    """
    return str(cast(nodes.Element, node)["title"])


class TimelineDirective(ContainerDirective):
    """Draw the ``timeline-item`` directives inside it as one timeline."""

    part = timeline_item
    option_spec: ClassVar[dict[str, Any]] = {"compact": directives.flag}

    def container(self) -> nodes.Element:
        """Build the timeline node.

        Returns:
            The empty timeline.
        """
        return timeline(compact="compact" in self.options)


class TimelineItemDirective(SphinxDirective):
    """One event on a timeline. The argument is its title."""

    has_content = True
    required_arguments = 1
    final_argument_whitespace = True
    option_spec: ClassVar[dict[str, Any]] = {
        "date": directives.unchanged,
        "place": directives.unchanged,
        "badge": directives.unchanged,
        "name": directives.unchanged,
    }

    def run(self) -> list[nodes.Node]:
        """Build the item from its title, date, place and body.

        Returns:
            The item node.
        """
        item = timeline_item(
            title=self.arguments[0],
            date=self.options.get("date", ""),
            place=self.options.get("place", ""),
            badge=self.options.get("badge", ""),
        )
        self.set_source_info(item)
        self.add_name(item)
        self.state.nested_parse(self.content, self.content_offset, item)
        return [item]


def visit_timeline(translator: HTML5Translator, node: timeline) -> None:
    """Open the timeline's list.

    Args:
        translator: The HTML translator writing the page.
        node: The timeline.
    """
    side = "timeline-compact" if node["compact"] else "max-md:timeline-compact"
    open_tag(translator, node, "div", "daisy-timeline")
    translator.body.append(
        f'<ul class="timeline timeline-snap-icon timeline-vertical {side}">'
    )


def depart_timeline(translator: HTML5Translator, node: timeline) -> None:
    """Close the timeline's list.

    Args:
        translator: The HTML translator writing the page.
        node: The timeline.
    """
    translator.body.append("</ul></div>")


def visit_timeline_item(translator: HTML5Translator, node: timeline_item) -> None:
    """Open one event: the line above it, its dot, and the start of its box.

    Args:
        translator: The HTML translator writing the page.
        node: The event.
    """
    parent = node.parent
    index = parent.index(node)
    start = not parent["compact"] and index % 2 == 0
    box = "timeline-start md:text-end" if start else "timeline-end"
    head = [
        translator.starttag(node, "li", suffix=""),
        LINE if index else "",
        f'<div class="timeline-middle">{DOT}</div>',
        f'<div class="{box} mb-10 daisy-timeline-box">',
    ]
    if node["date"]:
        date = escape(node["date"])
        head.append(f'<p class="font-mono text-sm text-base-content/70">{date}</p>')
    badge = ""
    if node["badge"]:
        label = escape(node["badge"])
        badge = f' <span class="{BADGE_CLASSES}">{label}</span>'
    head.append(f'<p class="text-lg font-bold">{escape(node["title"])}{badge}</p>')
    if node["place"]:
        head.append(f'<p class="text-base-content/80">{escape(node["place"])}</p>')
    head.append(f'<div class="{BODY_CLASS} mt-2">')
    translator.body.append("".join(head))


def depart_timeline_item(translator: HTML5Translator, node: timeline_item) -> None:
    """Close one event, and draw the line below it unless it is the last.

    Args:
        translator: The HTML translator writing the page.
        node: The event.
    """
    last = node.parent.index(node) == len(node.parent.children) - 1
    translator.body.append("</div></div>" + ("" if last else LINE) + "</li>")


def label_items(app: Sphinx) -> None:
    """Make an item's ``:name:`` a label that links show by the item's title.

    Sphinx's standard domain copies the enumerable nodes it knows when it is created.
    A site that selects the theme by ``html_theme`` alone loads the theme after that,
    so the item is added to the domain's own list as well as to the registry.

    Args:
        app: The Sphinx application building the site.
    """
    domain = cast(StandardDomain, app.env.get_domain("std"))
    domain.enumerable_nodes[timeline_item] = (FIGTYPE, title_of)


def register(app: Sphinx) -> None:
    """Register the timeline's directives and nodes.

    Args:
        app: The Sphinx application building the site.
    """
    part_of(timeline_item, timeline, ("timeline-item", "timeline"))
    app.add_node(timeline, html=(visit_timeline, depart_timeline))
    app.add_enumerable_node(
        timeline_item,
        FIGTYPE,
        title_of,
        html=(visit_timeline_item, depart_timeline_item),
    )
    app.add_directive("timeline", TimelineDirective)
    app.add_directive("timeline-item", TimelineItemDirective)
    app.connect("builder-inited", label_items)
