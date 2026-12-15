# Tasks: Show what a page belongs to above its title

## Phase 1: User Story 1 — a site author labels each page with what it belongs to (P1)

### Group 1 — the section, the option and the heading group

- [x] T001 [US1] Test first: `SiteNavigation.section()` returns the top-level entry's link for a
  page below it, at any depth, and `None` for the front page, a top-level page (including one also
  listed under another section) and a page in no toctree; an explicit toctree title is the name. Then the method, built on `section_doc`.
- [x] T002 [US1] Test first: `Eyebrows` reads the option (`""`, `False`, `"false"` none, `"section"`,
  an unknown word warns once and draws none) and the metadata (text, `false` in any case, empty,
  text with markup characters, and the text `null`). Then `eyebrow.py` and `page_eyebrow = ""` in `theme.toml`, with
  `check_eyebrow` connected in `__init__.py`.
- [x] T003 [US1] Test first, on a new `tests/roots/test-eyebrow/`: with the option unset every page
  is as before; with `section` the right pages have `<p class="daisy-sphinx-eyebrow">` before the
  `h1` inside one `hgroup`, and only the first top-level heading gets one; metadata text is escaped
  and unlinked in Markdown and reStructuredText; the `:eyebrow:` field is not drawn; the page
  `<title>`, the navigation entries and the search index do not change; a `-b json` build carries
  the eyebrow; the test root's Markdown off-switch pages use `eyebrow: false` and an empty value, which MyST hands over as `'False'` and `'null'`; on a hidden-heading page the eyebrow has no link, and on a visible one the link goes to the section and comes before the title's own heading link; the build has no warnings. Then `open_eyebrow`, `is_page_title` and the closing `</hgroup>` in `body.py`.

### Group 2 — the look and the documentation

- [x] T004 [US1] The prototype's rules in `assets/content.css`, `npm run build`, and the contrast
  measured against the default light and dark themes.
- [x] T005 [US1] Docs: "The eyebrow" in `docs/reference/page.md`, `page_eyebrow` in
  `docs/reference/options.md`, the kitchen-sink pages and `docs/conf.py`, the README feature list
  and `CHANGELOG.md`. The docs build with `-W`.

## Phase 2: User Story 2 — a reader sees where a page belongs and goes there (P2)

### Group 3 — the check against the prototype

- [x] T006 [US2] The seven pages of SC-001 compared with `prototype-page-eyebrow` at 390 and 1440 px,
  light and dark, and the hidden-heading page and `kitchen-sink/lists` walked with the keyboard
  (SC-003). Checked by eye and by measurement, not by a browser test.
- [x] T007 [US2] SC-002: the eyebrow's default colour measured against the page surface in daisyUI's
  default light and dark themes, at 4.5:1 or more; the figures go in the pull request.

## Review fixes

- [x] T008 [US1] The navigation test reads the navigation the theme writes and cannot compare two empty lists.
- [x] T009 [US1] The gap after a title with an eyebrow matches the gap after a plain title, in the two rules that read the title's heading.
- [x] T010 [US1] The option is read from the page context, not re-validated for every page, and any word other than empty, `false` and `section` warns.
- [x] T011 [US1] A quoted `"No"` is shown as written from real front matter, the reference names the quoting and the word `null`, and the section reuses the entry listing of the header links.
