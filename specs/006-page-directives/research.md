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

**Growing the catalogue.** Adopted. The component directives go in a package,
`sphinx_daisyui.directives` (not `components`, which `CONTEXT.md` keeps for templates placed in a
component list), with one module per component and a shared `base` module holding what every
component needs: a container directive that parses its content, keeps only the child nodes it
accepts and warns for the rest (and for an empty container), a check that warns for a part
written outside its container, and a helper that writes an opening tag with the escape class and
escaped attributes. The package's `setup` registers every module listed in one tuple, so adding a
component is one module and one line.

### Settled for the plan

- **Labels.** Sphinx's standard domain makes a `:name:` a label `{ref}` can reach without a title
  only for sections, rubrics, terms and enumerable nodes; any other node gets an anonymous label,
  and `{ref}` to it fails unless a title is given. Registering the item node with
  `app.add_enumerable_node`, with a title getter that returns the item's title, makes the name a
  full label whose link text is the title. When a site selects the theme with `html_theme` alone,
  the standard domain has already copied the registry's enumerable nodes before the theme's
  `setup` runs, so a `builder-inited` handler also adds the item node to the domain's own
  `enumerable_nodes` (checked by the design review on a full and an incremental build, Sphinx 7.4
  and 9.2). Two items with the same name in different files give Sphinx's duplicate-label
  warning; in one file, docutils' duplicate-target warning. Nothing numbers the items: numbering
  only shows where a visitor writes it.
- **Parsing.** `SphinxDirective.parse_content_to_nodes` (Sphinx 7.4+) parses a directive's body
  into nodes, so a container sees its children as nodes and can check each one's type. Each node
  carries its source and line, so a warning can be given `location=` that node.
- **When the directives exist.** The theme's `setup` runs when a site selects the theme, before
  any page is read, so the directives exist for HTML builds. Other builders do not load the
  theme, and no requirement asks for them, so the nodes have HTML visitors only.
- **MyST.** `parse_content_to_nodes` gives each child its file and line in colon and backtick
  fences, on Sphinx 9.2 and on 7.4.7 with myst-parser 5.2 (design review probe).
- **The stylesheet.** `theme.css` reads class names from `src/sphinx_daisyui/*.py` only. A
  `@source "../src/sphinx_daisyui/directives/*.py"` line takes in the new package.
- **MyST in tests.** `myst-parser` is in the `docs` group only. The test site needs it to check
  the MyST forms, so it joins the `dev` group as well; the package never imports it, so `deptry`
  is unaffected.

## What already exists

- Timeline directives, nodes and visitors: the prototype (`92046eb:src/sphinx_daisyui/timeline.py`),
  ported.
- Timeline styles: the prototype's six rules in `assets/content.css`, ported.
- Parsing a directive body into nodes: Sphinx, `SphinxDirective.parse_content_to_nodes`.
- `:name:` as a referenceable label: Sphinx, `add_name` and `add_enumerable_node`.
- Escaping text values: `markupsafe.escape`, as Article V names; attributes and ids through the
  translator's `starttag`, which escapes them.
- A role producing an inline element with classes: docutils, `nodes.inline`; Sphinx's
  `SphinxRole`.
- List and badge looks: daisyUI's `list`, `list-row` and `badge`.
- Checking built markup in tests: this repo, `tests/test_templates/page.py` (`Page`).
- The shared base (container directive, the outside-its-container check, the opening-tag helper)
  and the registration tuple: new code, about fifty lines.
