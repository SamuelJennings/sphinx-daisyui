# Tasks: daisyUI components in a page

## Phase 1: Foundation

- [ ] T001 Add `myst-parser` to the `dev` dependency group (`uv add --group dev`), `uv lock`;
  `uv run deptry .` stays green.
- [ ] T002 Create `tests/roots/test-page-components/` (conf loading `myst_parser` with
  `colon_fence`; `index.rst` with a toctree; empty `rst.rst`, `myst.md`, `links.rst`) and
  `tests/roots/test-page-components-warnings/`, and a smoke test in
  `tests/test_templates/test_page_components.py` that builds the first with warnings as errors.

## Phase 2: User Story 1 — a site author writes a daisyUI component in a page (P1)

### Group 1 — the shared base and the timeline

- [ ] T003 [US1] Test first: a timeline in reStructuredText and MyST draws one `<ul>` of items in
  the order written, with the marker and lines; date, title, place and badge present when set and
  absent when not; a one-item timeline has no line; alternating sides without `:compact:`, one side
  with it; hostile values escaped; `aria-hidden` on the marker and lines; a timeline inside an
  element with the escape class draws the same.
- [ ] T004 [US1] `components/base.py` (`ContainerDirective`, `open_tag`, `BODY_CLASS`,
  passthrough visitors) and `components/__init__.py` (`COMPONENTS`, `setup`); call it from
  `sphinx_daisyui.setup`.
- [ ] T005 [US1] `components/timeline.py`: port the prototype's nodes, directives and visitors onto
  the base; `aria-hidden` on each `<hr>`; `add_enumerable_node` with the title getter.
- [ ] T006 [US1] Test first, then make pass: `:ref:` to an item's `:name:` from another page links
  to the item's id with the item's title as text; with a given title, that title.
- [ ] T007 [US1] Port the prototype's timeline rules into `assets/content.css` under `BODY_CLASS`;
  `@source "../src/sphinx_daisyui/components"` in `assets/theme.css`; `npm run build`; a test reads
  the compiled stylesheet for the timeline's classes.

### Group 2 — the list, the badge and the warnings

- [ ] T008 [US1] Test first, then `components/daisylist.py`: a `list` of `list-row` directives in
  reStructuredText and MyST draws one daisyUI list with one row per directive in order; a row's
  top-level parts become the row's children, the first growing; hostile content escaped.
- [ ] T009 [US1] Test first, then `components/badge.py`: `:badge:` / `{badge}` draws its text as an
  inline daisyUI badge, escaped; empty text draws nothing.
- [ ] T010 [US1] Test first, then make pass: the warnings root warns, naming file and line, for an
  empty timeline, an empty list, an empty row, a paragraph in a timeline and in a list, and a
  duplicate `:name:` (Sphinx's own warning); the empty ones draw nothing.
- [ ] T011 [US1] Test: a site that lists `sphinx_daisyui` in `extensions` builds the components
  with the text builder, keeping their content.
- [ ] T012 [US1] Test: the compiled stylesheet holds `list`, `list-row`, `list-col-grow` and
  `badge`.

### Group 3 — the rules and the documentation

- [ ] T013 [US1] Amend Article XIII in `CONSTITUTION.md`; define **component directive** and
  **component catalogue** in `CONTEXT.md`.
- [ ] T014 [US1] Docs: "Components in a page" in `docs/reference/page-body.md` (the catalogue,
  each component's options, reStructuredText and MyST examples, how to reach an item's name);
  `docs/kitchen-sink/components.md` showing every component; `CHANGELOG.md`. The docs build with
  `-W`.
- [ ] T015 [US1] Real-world check: samueljennings.dev's `index`, `career` and `education` built
  with the prototype and with this branch, compared at 390, 1100 and 1600 pixels in light and dark.
