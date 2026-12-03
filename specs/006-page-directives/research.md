# Research

## Assumptions checked

Run before the specification gate, 2026-12-02.

- **The prototype's timeline is in use.** samueljennings.dev on `publish-articles` is built against
  `92046eb` (port 8064). `career.md` and `education.md` use `timeline` with `:compact:` and
  `timeline-item` with `:name:` and `:badge:`.
- **daisyUI classes in the theme's sources are compiled.** `assets/theme.css` declares
  `@source "../src/sphinx_daisyui/*.py"`, so classes written in a directive's module reach the
  shipped stylesheet, as the prototype's timeline classes do.
- **daisyUI 5 has the list component.** `list` and `list-row` are daisyUI 5 classes; a row lays
  its children out as columns.

## Research for the build

Run against `main` at `15e7782` (FS-007 merged), 2026-12-03.

### The specification against what was delivered since

FS-007 (ABlog's pages) was delivered after this specification was written. It draws ABlog's rows
with daisyUI's `list`, `list-row` and `badge` classes written straight into its templates, which
is what this specification's assumptions already say. Nothing here contradicts it.

### Planning notes

**The prototype.** Adopted. `prototype-timeline` up to `92046eb` holds the timeline in
`src/sphinx_daisyui/timeline.py` (two nodes, two directives, two HTML visitors), its registration
in `setup`, six rules at the end of `assets/content.css`, and `badge-accent badge-sm align-middle`
in `theme.css`'s inline source list. The markup the visitors write (the marker, the `<hr>` lines,
the alternating box, the date, title, badge and place lines, the body wrapper) and the six rules
are carried across as they are. Two things change, each required by the specification: content
that is not an item now warns (the prototype drops it silently), and the `<hr>` lines and the
marker are hidden from screen readers (FR-004; the marker already is). The look is unchanged.
The avatar, the wordmark and the layout changes on the branch are left behind, as the
specification says.

**The real-world check.** Adopted. samueljennings.dev uses `timeline` with `:compact:` on
`index.md`, `career.md` and `education.md`, and `timeline-item` with `:name:`, `:date:`,
`:place:` and `:badge:`. `index.md` links to `career.md#gfz-postdoc`, so an item's `:name:` must
stay its id. The site is built twice into scratch directories, once with the prototype and once
with this branch installed, with its avatar and wordmark directives replaced locally, and the
three pages compared at 390, 1100 and 1600 pixels in light and dark.

**Growing the catalogue.** Adopted. The components go in a package, `sphinx_daisyui.components`,
with one module per component and a shared `base` module holding what every component needs:
a container directive that parses its content, keeps only the child nodes it accepts and warns
for the rest (and for an empty container), a helper that writes an opening tag with the escape
class and escaped attributes, and the visitors that let other builders pass a component's content
through. The package's `setup` registers every module listed in one tuple, so adding a component
is one module and one line.

### Settled for the plan

- **Labels.** Sphinx's standard domain makes a `:name:` a label `{ref}` can reach without a title
  only for sections, rubrics, terms and enumerable nodes; any other node gets an anonymous label,
  and `{ref}` to it fails with "undefined label" unless a title is given. Registering the item
  node with `app.add_enumerable_node`, with a title getter that returns the item's title, makes
  the name a full label whose link text is the title. Sphinx's own duplicate-label warning then
  applies. Nothing numbers the items: numbering only shows where a visitor writes it.
- **Parsing.** `SphinxDirective.parse_content_to_nodes` (Sphinx 7.4+) parses a directive's body
  into nodes, so a container sees its children as nodes and can check each one's type. Each node
  carries its source and line, so a warning can be given `location=` that node.
- **When the directives exist.** The theme's `setup` runs when a site selects the theme, so the
  directives exist for HTML builds. A site that also lists `sphinx_daisyui` in `extensions` runs
  `setup` for every builder, so the nodes get visitors for the text, LaTeX, manual page and
  Texinfo writers that write their content through and skip the HTML-only decoration.
- **The stylesheet.** `theme.css` reads class names from `src/sphinx_daisyui/*.py` only. A
  `@source "../src/sphinx_daisyui/components"` line takes in the new package.
- **MyST in tests.** `myst-parser` is in the `docs` group only. The test site needs it to check
  the MyST forms, so it joins the `dev` group as well; the package never imports it, so `deptry`
  is unaffected.

## What already exists

- Timeline directives, nodes and visitors: the prototype (`92046eb:src/sphinx_daisyui/timeline.py`),
  ported.
- Timeline styles: the prototype's six rules in `assets/content.css`, ported.
- Parsing a directive body into nodes: Sphinx, `SphinxDirective.parse_content_to_nodes`.
- `:name:` as a referenceable label: Sphinx, `add_name` and `add_enumerable_node`.
- Escaping attribute and text values: Sphinx's HTML translator, `encode` and `attval`.
- A role producing an inline element with classes: docutils, `nodes.inline`; Sphinx's
  `SphinxRole`.
- List and badge looks: daisyUI's `list`, `list-row` and `badge`.
- Checking built markup in tests: this repo, `tests/test_templates/page.py` (`Page`).
- The shared base for containers and the registration tuple: new code, about forty lines.
