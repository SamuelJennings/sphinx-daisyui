# Tasks: Show what a page belongs to above its title

## Phase 1: User Story 1 — a site author labels each page with what it belongs to (P1)

### Group 1 — the section, the option and the heading group

- [ ] T001 [US1] Test first: `SiteNavigation.section()` returns the top-level entry's link for a
  page below it, at any depth, and `None` for the front page, a top-level page and a page in no
  toctree; an explicit toctree title is the name. Then the method, built on `section_doc`.
- [ ] T002 [US1] Test first: `Eyebrows` reads the option (`""`, `False`, `"false"` none, `"section"`,
  an unknown word warns once and draws none) and the metadata (text, `false` in any case, empty,
  text with markup characters). Then `eyebrow.py` and `page_eyebrow = ""` in `theme.toml`, with
  `check_eyebrow` connected in `__init__.py`.
- [ ] T003 [US1] Test first, on a new `tests/roots/test-eyebrow/`: with the option unset every page
  is as before; with `section` the right pages have `<p class="daisy-sphinx-eyebrow">` before the
  `h1` inside one `hgroup`, and only the first top-level heading gets one; metadata text is escaped
  and unlinked in Markdown and reStructuredText; the `:eyebrow:` field is not drawn; the page
  `<title>`, the navigation entries and the search index do not change; a `-b json` build carries
  the eyebrow. Then `open_eyebrow`, `is_page_title` and the closing `</hgroup>` in `body.py`.

### Group 2 — the look and the documentation

- [ ] T004 [US1] The prototype's rules in `assets/content.css`, `npm run build`, and the contrast
  measured against the default light and dark themes.
- [ ] T005 [US1] Docs: "The eyebrow" in `docs/reference/page.md`, `page_eyebrow` in
  `docs/reference/options.md`, the kitchen-sink pages and `docs/conf.py`, the README feature list
  and `CHANGELOG.md`. The docs build with `-W`.

## Phase 2: User Story 2 — a reader sees where a page belongs and goes there (P2)

### Group 3 — the reader's page

- [ ] T006 [US2] Test first: on a hidden-heading page the eyebrow text is in the heading group and
  has no link; on a visible one the link goes to the section's page and comes before the title's
  own heading link in the document.
- [ ] T007 [US2] The link left out of a hidden heading's eyebrow in `body.py`, read from the page's
  metadata as `events.py` reads it.
