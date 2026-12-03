# Tasks: daisyUI components in a page

## Phase 1: Foundation

- [ ] T001 Add `myst-parser` to the `dev` dependency group (`uv add --group dev`), `uv lock`;
  `uv run deptry .` stays green.
- [ ] T002 Create `tests/roots/test-directives/` (selects the theme by `html_theme` only, loads
  `myst_parser` with `colon_fence`; `index.rst` with a toctree; empty `rst.rst`, `myst.md`,
  `links.rst`) and `tests/roots/test-directives-warnings/`, and a smoke test in
  `tests/test_directives/test_base.py` that builds the first with warnings as errors.

## Phase 2: User Story 1 — a site author writes a daisyUI component in a page (P1)

### Group 1 — the shared base and the timeline

- [ ] T003 [US1] Test first, `tests/test_directives/test_timeline.py`: a timeline in
  reStructuredText and MyST draws one `<ul>` of items in the order written, with the marker and
  lines; date, title, place and badge present when set and absent when not; a one-item timeline has
  no line; alternating sides without `:compact:`, one side with it; hostile values escaped;
  `aria-hidden` on the marker and lines; a comment inside is dropped silently; warnings with file
  and line for an empty timeline, a paragraph in a timeline and a `timeline-item` outside one,
  each drawing nothing.
- [ ] T004 [US1] `directives/base.py` (`ContainerDirective`, the outside-its-container check,
  `open_tag`, `BODY_CLASS`) and `directives/__init__.py` (`DIRECTIVES`, `setup`); call it from
  `sphinx_daisyui.setup`. `tests/test_directives/test_base.py` covers the base through a
  container test directive only where the timeline tests do not.
- [ ] T005 [US1] `directives/timeline.py`: port the prototype's nodes, directives, visitors and
  position lookups onto the base; `aria-hidden` on each `<hr>`; `markupsafe.escape` for text; the
  id through `starttag`.
- [ ] T006 [US1] Test first, then make pass: in the site that selects the theme by `html_theme`
  only, `:ref:` to an item's `:name:` from another page links to the item's id with the item's
  title as text, and with a given title, that title; two items with one name in different files
  give Sphinx's duplicate-label warning. `add_enumerable_node` plus the `builder-inited` handler
  adding the item to the standard domain's `enumerable_nodes`. The test must fail with the handler
  removed.
- [ ] T007 [US1] Port the prototype's timeline rules into `assets/content.css`, the body rules
  under `@scope (.daisy-directive-body) to (.daisy-sphinx-escape)`;
  `@source "../src/sphinx_daisyui/directives/*.py"` in `assets/theme.css`; `npm run build`; a test
  reads the compiled stylesheet for `timeline-snap-icon` and `timeline-compact`.

### Group 2 — the list and the badge

- [ ] T008 [US1] Test first, `tests/test_directives/test_daisylist.py`, then
  `directives/daisylist.py`: a `list` of `list-row` directives in reStructuredText and MyST draws
  one daisyUI list with one row per directive in order; a row's top-level parts become the row's
  children, the first growing; hostile content escaped; warnings with file and line for an empty
  list, an empty row, a paragraph in a list and a `list-row` outside one, each drawing nothing; a
  list nested in a timeline item is drawn as a list.
- [ ] T009 [US1] Test first, `tests/test_directives/test_badge.py`, then `directives/badge.py`:
  `:badge:` / `{badge}` draws its text as an inline daisyUI badge, escaped; empty text draws
  nothing.

### Group 3 — the rules and the documentation

- [ ] T010 [US1] Amend Article XIII in `CONSTITUTION.md`; define **component directive** and
  **component catalogue** in `CONTEXT.md`; reword the README's "What it is not".
- [ ] T011 [US1] Docs: "Component directives" in `docs/reference/page-body.md` (the catalogue,
  each component's options, reStructuredText and MyST examples, reaching an item by `:name:`
  rather than a label written before it); `docs/kitchen-sink/component-directives.md` showing
  every component; `CHANGELOG.md`. The docs build with `-W`.
- [ ] T012 [US1] Real-world check: samueljennings.dev's `index`, `career` and `education` built
  with the prototype and with this branch, compared at 390, 1100 and 1600 pixels in light and
  dark; nested list and list spacing checked by eye; the kitchen-sink page walked with the
  keyboard and a screen reader (SC-004), `role="list"` added only if list semantics are lost.
