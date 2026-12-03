# Implementation Plan: daisyUI components in a page

**Branch**: `006-page-directives` | **Spec**: `spec.md` | **Research**: `research.md`

## Summary

A new package, `sphinx_daisyui.directives`, registers the component catalogue's directives and
role when the theme loads. The timeline is ported from the prototype. The list and the badge are
new and draw daisyUI's own `list`, `list-row` and `badge`. A shared base keeps the rules every
component directive meets (accepted children, the warning for anything else, the empty warning,
the warning for a part outside its container, the escape class, escaping) in one place.
Article XIII, `CONTEXT.md` and the README are amended, and the theme's reference and the kitchen
sink get a section and a page.

## Technical context

Python 3.11+, Sphinx 7.4–9.2, docutils, daisyUI 5.8.1, Tailwind 4, pytest with `sphinx.testing`.
`myst-parser` joins the `dev` group so the test site can check the MyST forms. CI's Sphinx 7.4 and
8.2 legs get myst-parser 5.2, which declares Sphinx 8 or later but parses these directives on 7.4
(design review probe); a failure there is a watch item.

## Constitution check

- **V (escaping)**: text a component writes goes through `markupsafe.escape`; ids and other
  attributes go through the translator's `starttag`, which escapes them. Tests feed titles, dates,
  places, badges, row content and names that hold `<`, `&` and `"`.
- **VI (documentation)**: a "Component directives" section in `docs/reference/page-body.md` with
  the catalogue and each component in reStructuredText and MyST;
  `docs/kitchen-sink/component-directives.md`; `CHANGELOG.md`; the README's "What it is not" no
  longer says the theme adds no directive.
- **VII (dependencies)**: `myst-parser` in `dev` only; the package imports nothing new.
- **XI (tokens)**: daisyUI's component classes and `base-content` opacity utilities only.
- **XII (shipped stylesheet)**: `@source "../src/sphinx_daisyui/directives/*.py"` in `theme.css`;
  a test reads the compiled stylesheet for the timeline's own classes.
- **XIII (amended here)**: the article allows a directive or role that draws one of daisyUI's own
  components Sphinx writes no markup for, or that the maintainers approve. It names none.
- **XIV (accessibility)**: the timeline and the list are `<ul>`/`<li>`; the timeline's marker and
  lines carry `aria-hidden="true"`; links inside a component get the browser's own focus ring
  (the page-body focus rule stops at the escape class). The walk checks list semantics in Safari
  and adds `role="list"` only if VoiceOver loses them.

## Design

### The package

```
src/sphinx_daisyui/directives/
  __init__.py   DIRECTIVES = (timeline, daisylist, badge); setup(app) calls each module's register(app)
  base.py       ContainerDirective, open_tag(), BODY_CLASS, the outside-its-container check
  timeline.py   timeline / timeline_item nodes, TimelineDirective, TimelineItemDirective, HTML visitors
  daisylist.py  daisy_list / list_row nodes, ListDirective, ListRowDirective, HTML visitors
  badge.py      badge role
```

`sphinx_daisyui.setup` calls `directives.setup(app)`. The list module is `daisylist` so it does
not shadow the built-in `list`. "Component" alone stays the word for templates in a component
list; this package, its tests and its pages use "component directive".

### The shared base

- `ContainerDirective(SphinxDirective)`: `has_content = True`; subclasses set `node_class` and
  `accepts` (a tuple of child node types). `run()` builds the node, parses the body with
  `parse_content_to_nodes`, keeps the children of the accepted types, drops comments silently,
  warns for each other child with `location=` that child ("content in a {name} that is not a
  {part} is left out"), and, when nothing is kept, warns "{name} is empty" with the directive's
  location and returns `[]`.
- Parts outside their container: each module declares its part node and its container
  (`timeline_item` in `timeline`, `list_row` in `daisy_list`). A `doctree-read` handler in the base
  finds a part whose parent is not its container, warns with its location, and removes it, so a
  stray `timeline-item` neither crashes the build nor writes an `<li>` with no list.
- `open_tag(translator, node, tag, classes, **attrs)` writes `translator.starttag` with the escape
  class added, so every block component's outer element carries it and its attributes and ids
  are escaped.
- `BODY_CLASS = "daisy-directive-body"`: the wrapper around authored content inside a component.
  The prototype's `.daisy-timeline-body` rules become this class's rules, inside
  `@scope (.daisy-directive-body) to (.daisy-sphinx-escape)`, so they shape the Sphinx content
  in an item or row and never reach a daisyUI component nested in it.

### Timeline (ported)

Nodes `timeline` and `timeline_item` as in the prototype. `TimelineDirective` is a
`ContainerDirective` accepting `timeline_item`, with `:compact:`. `TimelineItemDirective` takes
the title argument and `:date:`, `:place:`, `:badge:`, `:name:`, calls `add_name`, and parses its
body into the item. The visitors keep the prototype's position lookups and write its markup
unchanged except `aria-hidden="true"` on each `<hr>`, `markupsafe.escape` for text, and the item's
id through `starttag`. `timeline_item` is registered with
`add_enumerable_node(timeline_item, "timeline-item", title_getter=...)`, and a `builder-inited`
handler adds it to the standard domain's `enumerable_nodes` too, because the domain has copied the
registry before the theme's `setup` runs when the theme is chosen by `html_theme` alone.

### List

`list` is a `ContainerDirective` accepting `list_row`, drawn as
`<ul class="daisy-sphinx-escape daisy-directive list">`. `list-row` takes content only; each
top-level node of its content becomes one part of the row: `<li class="list-row">` whose children
are the parts, each wrapped in a `<div>` with `BODY_CLASS`, so daisyUI's grid lays them out in
columns. The first part is given `list-col-grow`, so the title takes the free width, as daisyUI's
own examples do. An empty row warns and is left out.

### Badge

`badge` role returns `nodes.inline(text, text, classes=["badge"])`; Sphinx writes it as
`<span class="badge">`, escaped. Empty text returns no node. Registered with `app.add_role`.

### Styles

`content.css` gains the prototype's timeline rules, the body rules under the scoped
`BODY_CLASS`, and `.daisy-directive { margin-block: 1.5rem }` for the list (the prototype's
`.daisy-timeline` margin stays as it is). `theme.css` gains the `@source` line, and the inline
`badge-accent badge-sm align-middle` classes move into the timeline module, where the source scan
finds them.

### Constitution, context and README

Article XIII is reworded to allow component directives. `CONTEXT.md` defines **component
directive** and **component catalogue**, and says "component" alone still means a template in a
component list. The README's "What it is not" drops "a collection of new directives or roles" in
favour of saying the theme adds directives only for daisyUI components.

## Tests

Mirroring the package: `tests/test_directives/test_base.py`, `test_timeline.py`,
`test_daisylist.py`, `test_badge.py`, with `Page` from `tests/test_templates/page.py`. Test sites:

- `tests/roots/test-directives/`: selects the theme by `html_theme` only and loads `myst_parser`.
  `rst.rst` has every component in reStructuredText with every option set and unset, a compact and
  a non-compact timeline, a one-item timeline, a list with rows of several parts, badges inline,
  hostile values in every field, a comment inside a timeline, and a list nested in a timeline item;
  `myst.md` has the same in MyST; `links.rst` has `:ref:` to an item's name with and without a
  title. Built with warnings as errors.
- `tests/roots/test-directives-warnings/`: the empty timeline, list and row, a paragraph in a
  timeline and in a list, a part outside its container, an empty badge, and duplicate names across
  two files and within one. Built without `-W`; each warning checked for its file and line.

Every component's warning cases are written in that component's failing-first task, so each test
fails before its code exists. A published component's markup and classes are its behaviour (the
testing standard), so they are checked.

## Real-world check

samueljennings.dev built with the prototype and with this branch. `career.md` and `education.md`
build unchanged; `index.md` has its avatar and wordmark directives replaced locally. The three
pages are compared at 390, 1100 and 1600 pixels in light and dark, the nested-list and list
spacing checked by eye, and the kitchen-sink page walked with the keyboard and a screen reader
(SC-004).

## Risks

- A site using the prototype's `.daisy-timeline-body` class in its own CSS loses it. Only the
  prototype ever shipped it, and samueljennings.dev does not use it.
- `add_enumerable_node` makes items count under `numfig`; nothing shows the number, and `:numref:`
  to an item needs a `numfig_format` entry. Neither is promised.
- A `(label)=` or `.. _label:` target written before an item inside a timeline is content the
  timeline leaves out, with a warning; the reference tells authors to use `:name:`.
