# Implementation Plan: daisyUI components in a page

**Branch**: `006-page-directives` | **Spec**: `spec.md` | **Research**: `research.md`

## Summary

A new package, `sphinx_daisyui.components`, registers the component catalogue's directives and
role when the theme loads. The timeline is ported from the prototype. The list and the badge are
new and draw daisyUI's own `list`, `list-row` and `badge`. A shared base keeps the rules every
component meets (accepted children, the warning for anything else, the empty warning, the escape
class, escaping) in one place. Article XIII and `CONTEXT.md` are amended, and the theme's reference
and the kitchen sink get a section and a page.

## Technical context

Python 3.11+, Sphinx 7.4–9.2, docutils, daisyUI 5.8.1, Tailwind 4, pytest with `sphinx.testing`.
`myst-parser` joins the `dev` group so the test site can check the MyST forms.

## Constitution check

- **V (escaping)**: every value a component writes goes through the translator's `encode` (text)
  or `attval` (attributes). Tests feed titles, dates, places, badges, row content and names that
  hold `<`, `&` and `"`.
- **VI (documentation)**: a "Components in a page" section in `docs/reference/page-body.md` with
  the catalogue and each component in reStructuredText and MyST; `docs/kitchen-sink/components.md`;
  `CHANGELOG.md`.
- **VII (dependencies)**: `myst-parser` in `dev` only; the package imports nothing new.
- **XI (tokens)**: daisyUI's component classes and `base-content` opacity utilities only.
- **XII (shipped stylesheet)**: `@source "../src/sphinx_daisyui/components"` in `theme.css`; a test
  reads the compiled stylesheet for each component's classes.
- **XIII (amended here)**: the article allows a directive or role that draws one of daisyUI's own
  components Sphinx writes no markup for, or that the maintainers approve. It names none.
- **XIV (accessibility)**: the timeline and the list are `<ul>`/`<li>`; the timeline's marker and
  lines carry `aria-hidden="true"`; links inside keep the page's focus ring.

## Design

### The package

```
src/sphinx_daisyui/components/
  __init__.py   COMPONENTS = (timeline, daisylist, badge); setup(app) calls each module's register(app)
  base.py       ContainerDirective, open_tag(), passthrough visitors, BODY_CLASS
  timeline.py   timeline / timeline_item nodes, TimelineDirective, TimelineItemDirective, HTML visitors
  daisylist.py  daisy_list / list_row nodes, ListDirective, ListRowDirective, HTML visitors
  badge.py      badge role
```

`sphinx_daisyui.setup` calls `components.setup(app)`. The list module is `daisylist` so it does not
shadow the built-in `list`.

### The shared base

- `ContainerDirective(SphinxDirective)`: `has_content = True`; subclasses set `node_class` and
  `accepts` (a tuple of child node types). `run()` builds the node, parses the body with
  `parse_content_to_nodes`, keeps the children of the accepted types, warns for each other child
  with `location=` that child ("content in a {name} that is not a {accepted} is left out"), and,
  when nothing is kept, warns "{name} is empty" with the directive's location and returns `[]`.
  Before it returns, it calls `self.finish(node)` (a hook for options and for numbering the items).
- `open_tag(translator, node, tag, classes, **attrs)` writes `translator.starttag` with the escape
  class added, so every component's outer element carries it and its attributes are escaped.
- `BODY_CLASS = "daisy-component-body"`: the wrapper around authored content inside a component.
  The prototype's `.daisy-timeline-body` rules become this class's rules, so the list rows and
  timeline items share them (spacing of nested blocks, underlined links, list markers).
- `PASSTHROUGH = {"text": ..., "latex": ..., "man": ..., "texinfo": ...}`: visitors that write
  nothing of their own, so other builders keep the content.

### Timeline (ported)

Nodes `timeline` and `timeline_item` as in the prototype. `TimelineDirective` is a
`ContainerDirective` accepting `timeline_item`, with `:compact:`. `TimelineItemDirective` takes
the title argument and `:date:`, `:place:`, `:badge:`, `:name:`, calls `add_name`, and parses its
body into the item. `finish` numbers the items and marks the last, which the visitors read in
place of the prototype's position lookups. The visitors write the prototype's markup unchanged
except `aria-hidden="true"` on each `<hr>`. `timeline_item` is registered with
`add_enumerable_node(timeline_item, "timeline-item", title_getter=...)`, which makes its `:name:`
a full label with the item's title as link text.

### List

`list` is a `ContainerDirective` accepting `list_row`, drawn as
`<ul class="daisy-sphinx-escape list">`. `list-row` takes content only; each top-level node of its
content becomes one part of the row, drawn as `<li class="list-row">` whose children are the parts.
A paragraph is a part; a nested list is a part. Each part is wrapped in a `<div>` with
`BODY_CLASS`, so daisyUI's grid lays the parts out in columns. The first part is given
`list-col-grow`, so the title takes the free width, as daisyUI's own examples do. An empty row
warns and is left out.

### Badge

`badge` role returns `nodes.inline(text, text, classes=["badge"])`; Sphinx writes it as
`<span class="badge">`. Empty text returns no node. The role is registered with
`app.add_role("badge", ...)`.

### Styles

`content.css` gains the prototype's timeline rules under `BODY_CLASS` and `.daisy-timeline`.
`theme.css` gains `@source "../src/sphinx_daisyui/components"`, and the inline `badge-accent
badge-sm align-middle` classes move into the timeline module, where the source scan finds them.

### Constitution and context

Article XIII is reworded to allow component directives. `CONTEXT.md` defines **component
directive** and **component catalogue**, and says "component" alone still means a template in a
component list.

## Tests

A test site, `tests/roots/test-page-components/`, loads `myst_parser` and holds:

- `rst.rst`: every component in reStructuredText, every option set; a compact and a
  non-compact timeline; a one-item timeline; a list with rows of several parts; badges inline;
  hostile values in every field; a timeline inside a raw HTML element with the escape class.
- `myst.md`: the same components in MyST.
- `links.rst`: `:ref:` to an item's name, with and without a title.

A second root, `tests/roots/test-page-components-warnings/`, holds the warning cases (empty
timeline, empty list, empty row, a paragraph in a timeline, a duplicate `:name:`, an empty badge)
and is built without `-W`. `tests/test_templates/test_page_components.py` checks the markup with
`Page`: structure, order, ids, escaping, links, `aria-hidden`, the warnings (with file and line),
and that the compiled stylesheet holds each component's classes. A published component's classes
are its behaviour (the testing standard), so they are checked.

## Real-world check

samueljennings.dev built with the prototype and with this branch, its own pages unchanged except
its avatar and wordmark directives replaced locally; `index`, `career` and `education` compared at
390, 1100 and 1600 pixels in light and dark.

## Risks

- A site using the prototype's `.daisy-timeline-body` class in its own CSS loses it. Only the
  prototype ever shipped it, and samueljennings.dev does not use it.
- `add_enumerable_node` makes items count under `numfig`; nothing shows the number, and `:numref:`
  to an item needs a `numfig_format` entry. Neither is promised.
