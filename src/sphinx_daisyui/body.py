"""The page body: what the theme changes while Sphinx writes a page's content."""

import types
from typing import Any

from docutils import nodes
from markupsafe import escape
from sphinx import addnodes
from sphinx.application import Sphinx
from sphinx.locale import _, get_translation
from sphinx.util.math import get_node_equation_number
from sphinx.writers.html5 import HTML5Translator

from .events import HIDE_PAGE_HEADING
from .eyebrow import Eyebrows
from .icons import ICONS
from .navigation import NavigationMenu
from .options import ThemeOptions

translate = get_translation("sphinx")

REGION_CLASS = "daisy-sphinx-scroll"
ATTRIBUTION_SPACE = "\N{THIN SPACE}"
TOCTREE_OPEN_LEVELS = 2
ICON_CLASSES = "size-4.5 shrink-0"
ADMONITION_ICONS = {
    "note": "info",
    "seealso": "link",
    "tip": "lightbulb",
    "hint": "lightbulb",
    "important": "star",
    "warning": "triangle-alert",
    "caution": "triangle-alert",
    "attention": "triangle-alert",
    "danger": "octagon-x",
    "error": "octagon-x",
    "admonition-todo": "square-plus",
}
VERSION_ICONS = {
    "versionadded": "circle-plus",
    "versionchanged": "pencil",
    "deprecated": "triangle-alert",
    "versionremoved": "circle-x",
}


class PageBodyTranslator(HTML5Translator):
    """Changes to the HTML Sphinx writes for a page's content.

    ``install_translator`` puts this class in front of the translator the
    builder already uses, so an extension's own translator keeps working.

    Attributes:
        table_depth: How many tables the one being written is inside.
        page_title_seen: Whether the page's own title has been written.
    """

    table_depth = 0
    page_title_seen = False

    def region(self, name: str) -> str:
        """Write the opening tag of a focusable scroll region.

        Args:
            name: The region's accessible name.

        Returns:
            The opening tag, with its attribute values escaped.
        """
        return self.starttag(
            nodes.Element(),
            "div",
            "",
            CLASS=REGION_CLASS,
            role="region",
            tabindex="0",
            **{"aria-label": name},  # type: ignore[arg-type]
        )

    def visit_compact_paragraph(self, node: nodes.Element) -> None:
        """Draw a toctree written in a page as the sidebar's menu is drawn.

        The sidebar's own menu is rendered through this translator too, already
        decorated, so lists that carry the menu's class are left as they are.

        Args:
            node: The paragraph; only one holding a resolved toctree is changed.
        """
        menu = NavigationMenu(TOCTREE_OPEN_LEVELS)
        lists = [c for c in node.children if isinstance(c, nodes.bullet_list)]
        if node.get("toctree") and not any(menu.decorated(b) for b in lists):
            for bullets in lists:
                menu.decorate(bullets)
            menu.mark_captions(node)
        super().visit_compact_paragraph(node)

    def visit_table(self, node: nodes.table) -> None:
        """Put an outermost table in a scroll region named by its caption.

        Args:
            node: The table.
        """
        if self.table_depth == 0:
            captions = [child for child in node if isinstance(child, nodes.title)]
            name = captions[0].astext().strip() if captions else ""
            self.body.append(self.region(name or translate("Table")))
        self.table_depth += 1
        super().visit_table(node)

    def depart_table(self, node: nodes.table) -> None:
        """Close the table, and the region it sits in when it is outermost.

        Args:
            node: The table.
        """
        super().depart_table(node)
        self.table_depth -= 1
        if self.table_depth == 0:
            self.body.append("</div>\n")

    def visit_hlist(self, node: nodes.Element) -> None:
        """Put a horizontal list in a scroll region, as an outermost table is.

        Args:
            node: The horizontal list.
        """
        if self.table_depth == 0:
            self.body.append(self.region(translate("List")))
        self.table_depth += 1
        super().visit_hlist(node)

    def depart_hlist(self, node: nodes.Element) -> None:
        """Close the horizontal list, and its region when it is outermost.

        Args:
            node: The horizontal list.
        """
        super().depart_hlist(node)
        self.table_depth -= 1
        if self.table_depth == 0:
            self.body.append("</div>\n")

    def visit_math_block(self, node: nodes.math_block, math_env: str = "") -> None:
        """Put a display equation's notation in a scroll region.

        The id and the number stay outside the region, so the number does not
        scroll away from the equation it belongs to.

        Args:
            node: The display equation.
            math_env: The math environment, for the renderers that take one.

        Raises:
            nodes.SkipNode: Always, as the renderers do, once the equation is written.
        """
        if node.get("no-wrap", node.get("nowrap", False)):
            super().visit_math_block(node, math_env)
            return
        number = get_node_equation_number(self, node) if node.get("number") else ""
        self.body.append(
            self.starttag(node, "div", CLASS="math notranslate nohighlight")
        )
        if number:
            self.body.append(f'<span class="eqno">({number})')
            self.add_permalink_ref(node, _("Link to this equation"))
            self.body.append("</span>")
            name = translate("Equation %(number)s") % {"number": f"({number})"}
        else:
            name = translate("Equation")
        self.body.append(self.region(name))
        notation = node.deepcopy()
        notation["number"] = None
        notation["ids"] = []
        try:
            super().visit_math_block(notation, math_env)
        except nodes.SkipNode:
            pass
        else:
            super().depart_math_block(notation, math_env)
        self.body.append("</div></div>\n")
        raise nodes.SkipNode

    def permalink_text(self, node: Any) -> str:
        """Find the text of what a permalink belongs to.

        Args:
            node: The node the permalink is written for.

        Returns:
            The signature's name, the equation's number, or the text of the
            title or caption, whichever the node has.
        """
        if isinstance(node, addnodes.desc_signature):
            parts = [
                child
                for child in node.children
                if isinstance(child, (addnodes.desc_addname, addnodes.desc_name))
            ]
            return "".join(part.astext() for part in parts).strip()
        if isinstance(node, nodes.math_block):
            return f"({get_node_equation_number(self, node)})"
        for child in node.children:
            if isinstance(child, (nodes.title, nodes.caption)):
                return str(child.astext()).strip()
        return str(node.astext()).strip()

    def name_permalink(self, link: str, title: str, node: nodes.Element) -> str:
        """Give a permalink the name of what it belongs to.

        Args:
            link: The link as Sphinx wrote it.
            title: The link's title, such as "Link to this heading".
            node: The node the permalink is written for.

        Returns:
            The link with an ``aria-label`` holding the title and the node's text.
        """
        label = escape(f"{title}: {self.permalink_text(node)}")
        return link.replace(
            'class="headerlink"', f'class="headerlink" aria-label="{label}"', 1
        )

    def add_permalink_ref(self, node: nodes.Element, title: str) -> None:
        """Write Sphinx's permalink, named by the text it belongs to.

        Args:
            node: The node the permalink is written for.
            title: The link's title, such as "Link to this heading".
        """
        written = len(self.body)
        super().add_permalink_ref(node, title)
        if len(self.body) != written:
            self.body[-1] = self.name_permalink(self.body[-1], title, node)

    def depart_title(self, node: nodes.title) -> None:
        """Name the heading link that Sphinx writes itself under a contents list.

        A heading that links back to a contents list closes its back-link and
        writes its own permalink without calling ``add_permalink_ref``.

        Args:
            node: The title.
        """
        written = len(self.body)
        super().depart_title(node)
        for index in range(written, len(self.body)):
            link = self.body[index]
            if 'class="headerlink"' in link and "aria-label" not in link:
                title = _("Link to this heading")
                self.body[index] = self.name_permalink(link, title, node.parent)
        if node.get("daisy_eyebrow"):
            self.body.append("</hgroup>\n")

    def is_page_title(self, node: nodes.title) -> bool:
        """Tell whether a title is the page's own, its first top-level heading.

        Args:
            node: The title.

        Returns:
            Whether it is, which is true once for each page.
        """
        section = node.parent
        if self.page_title_seen or not isinstance(section, nodes.section):
            return False
        if not isinstance(section.parent, nodes.document):
            return False
        self.page_title_seen = True
        return True

    def open_eyebrow(self, node: nodes.title) -> None:
        """Write the eyebrow above the page's title, both inside one ``hgroup``.

        Args:
            node: The title, marked so that ``depart_title`` closes the group.
        """
        docname = getattr(self.builder, "current_docname", None)
        if not docname or not self.is_page_title(node):
            return
        eyebrow = Eyebrows(self.builder, docname).eyebrow()
        if eyebrow is None:
            return
        node["daisy_eyebrow"] = True
        text = str(escape(eyebrow.text))
        metadata = ThemeOptions(self.builder.env.metadata.get(docname, {}))
        if eyebrow.href and not metadata.flag(HIDE_PAGE_HEADING):
            link = self.starttag(nodes.Element(), "a", "", href=eyebrow.href)
            text = f"{link.strip()}{text}</a>"
        lang = f' lang="{escape(eyebrow.lang)}"' if eyebrow.lang else ""
        self.body.append(
            f'<hgroup class="daisy-sphinx-title-group"><p class="daisy-sphinx-eyebrow"'
            f"{lang}>{text}</p>"
        )

    def visit_title(self, node: nodes.title) -> None:
        """Start an admonition's title with the icon for its kind.

        The page's own title gets its eyebrow first, when it has one.

        Args:
            node: The title.
        """
        self.open_eyebrow(node)
        super().visit_title(node)
        parent = node.parent
        if isinstance(parent, nodes.Admonition) and isinstance(parent, nodes.Element):
            # Docutils and Sphinx name the kind by the node's class; an extension
            # such as sphinx.ext.todo marks its own kind with a class instead.
            kinds = [type(parent).__name__, *parent["classes"]]
            kind = next((k for k in kinds if k in ADMONITION_ICONS), "note")
            self.body.append(ICONS.svg(ADMONITION_ICONS[kind], ICON_CLASSES))

    def visit_versionmodified(self, node: nodes.Element) -> None:
        """Start a version note with the icon for what changed.

        Args:
            node: The version note.
        """
        super().visit_versionmodified(node)
        if node["type"] in VERSION_ICONS:
            self.body.append(ICONS.svg(VERSION_ICONS[node["type"]], ICON_CLASSES))

    def visit_attribution(self, node: nodes.Element) -> None:
        """Space a quotation's attribution the same however it was written.

        Args:
            node: The attribution.
        """
        first = node[0] if node.children else None
        if isinstance(first, nodes.Text):
            node.replace(first, nodes.Text(first.astext().lstrip()))
        super().visit_attribution(node)
        if self.settings.attribution == "dash":
            self.body.append(ATTRIBUTION_SPACE)


def install_translator(app: Sphinx) -> None:
    """Put the page-body changes in front of the builder's translator.

    Args:
        app: The Sphinx application building the site.
    """
    builder = app.builder
    if app.config.html_theme != "daisyui" or builder.format != "html":
        return
    base = app.registry.translators.get(builder.name, builder.default_translator_class)
    if base is None or issubclass(base, PageBodyTranslator):
        return
    translator = types.new_class("DaisyHTMLTranslator", (PageBodyTranslator, base), {})
    app.set_translator(builder.name, translator, override=True)
