"""What every component directive does the same way.

A container (a timeline, a list) keeps only the parts written for it, leaves
anything else out with a warning naming its file and line, and draws nothing when
it is empty. A part written outside its container is left out the same way. Every
component's outer element carries the escape class, so the page-body styles leave
daisyUI's look alone.
"""

from typing import Any, ClassVar, cast

from docutils import nodes
from sphinx.application import Sphinx
from sphinx.domains.std import StandardDomain
from sphinx.util import logging
from sphinx.util.docutils import SphinxDirective
from sphinx.writers.html5 import HTML5Translator

__all__ = ["BODY_CLASS", "ContainerDirective", "open_tag", "part_of", "setup", "warn"]

logger = logging.getLogger(__name__)

ESCAPE_CLASS = "daisy-sphinx-escape"
BODY_CLASS = "daisy-directive-body"

# Each part's node, mapped to its container's node and the two directives' names.
PARTS: dict[type[nodes.Element], tuple[type[nodes.Element], str, str]] = {}


def warn(message: str, location: Any) -> None:
    """Warn about a component directive, so a site can silence these alone.

    Args:
        message: What is wrong.
        location: The node, or the ``file:line`` text, the warning names.
    """
    logger.warning(message, location=location, type="daisyui", subtype="directive")


def part_of(
    part: type[nodes.Element], container: type[nodes.Element], names: tuple[str, str]
) -> None:
    """Record that a part is only drawn inside its container.

    Args:
        part: The part's node.
        container: The container's node.
        names: The part's directive name and the container's.
    """
    PARTS[part] = (container, *names)


class ContainerDirective(SphinxDirective):
    """A directive whose body holds only its parts, such as a timeline's items."""

    has_content = True
    part: ClassVar[type[nodes.Element]]

    def container(self) -> nodes.Element:
        """Build the empty container node from the directive's options.

        Returns:
            The container node.

        Raises:
            NotImplementedError: Every container directive builds its own node.
        """
        raise NotImplementedError

    def run(self) -> list[nodes.Node]:
        """Parse the body and keep the parts.

        Returns:
            The container holding its parts, or nothing when it has none.
        """
        node = self.container()
        self.set_source_info(node)
        part_name = PARTS[self.part][1]
        for child in self.parse_content_to_nodes():
            if isinstance(child, self.part):
                node += child
            elif not isinstance(child, nodes.comment):
                warn(
                    f"content in a {self.name} that is not a {part_name} is left out",
                    child,
                )
        if not node.children:
            warn(
                f"the {self.name} is empty, so it is left out",
                self.get_location(),
            )
            return []
        return [node]


def drop_stray_parts(app: Sphinx, doctree: nodes.document) -> None:
    """Leave out every part written outside its container, with a warning.

    Args:
        app: The Sphinx application building the site.
        doctree: The page just read.
    """
    for part, (container, part_name, container_name) in PARTS.items():
        for node in list(doctree.findall(part)):
            if not isinstance(node.parent, container):
                warn(f"a {part_name} outside a {container_name} is left out", node)
                forget_names(app, doctree, node)
                node.parent.remove(node)


def forget_names(app: Sphinx, doctree: nodes.document, node: nodes.Element) -> None:
    """Drop the labels of a part that is left out, so no link leads to it.

    Args:
        app: The Sphinx application building the site.
        doctree: The page the part was written in.
        node: The part.
    """
    std = cast(StandardDomain, app.env.get_domain("std"))
    for name in node["names"]:
        doctree.nameids.pop(name, None)
        doctree.nametypes.pop(name, None)
        if std.anonlabels.get(name, ("",))[0] == app.env.docname:
            std.anonlabels.pop(name)
            std.labels.pop(name, None)


def open_tag(
    translator: HTML5Translator,
    node: nodes.Element,
    tag: str,
    classes: str,
    **attributes: Any,
) -> None:
    """Open a component's outer element with the escape class, its attributes escaped.

    Args:
        translator: The HTML translator writing the page.
        node: The component's node.
        tag: The element to open.
        classes: The component's own classes.
        **attributes: Further attributes, such as ``role``.
    """
    translator.body.append(
        translator.starttag(
            node, tag, suffix="", CLASS=f"{ESCAPE_CLASS} {classes}", **attributes
        )
    )


def setup(app: Sphinx) -> None:
    """Register the rules every component directive shares.

    Args:
        app: The Sphinx application building the site.
    """
    app.connect("doctree-read", drop_stray_parts)
