# Tasks: A page without a visible heading

## Phase 1: Foundation

- [x] T001 Create `tests/roots/test-hide-heading/` (theme by `html_theme`, `myst_parser`; pages
  `rst-true.rst`, `myst-yes.md`, `one.rst`, `off.rst`, `plain.rst`, `headless.rst`) and a smoke test
  in `tests/test_templates/test_hide_heading.py` that builds it with warnings as errors.

## Phase 2: User Story 1 — a site author heads a page with something other than its title (P1)

### Group 1 — the metadata, the page and the styles

- [x] T002 [US1] Test first: the article carries `daisy-hide-page-heading` on exactly the three true pages;
  every page keeps its `h1`, `<title>` and navigation entry. Then the context flag in `events.py`
  (through `ThemeOptions.flag`), and the class in `layout.html`.
- [x] T003 [US1] The rules in `assets/content.css` (hidden heading, its link not displayed, the
  introduction selector, the pair margin) and `assets/frame.css` (the mode rules widened, the
  empty-`src` rule left logo-only); `npm run build`. No stylesheet test (testing standard §1); the
  styles are checked in T005 and the browser pass.

- [x] T006 [US1] A resized image's link (`a.image-reference`) is a block in the body flow, centred
  with its image or figure, inline when the image floats; the media page's images stay where they
  were on main.
- [x] T007 [US1] The mode rules for `only-light` and `only-dark` win over any body display rule
  (`!important`).

### Group 2 — documentation and the real-world check

- [x] T004 [US1] Docs: "Hiding the page heading" and the two classes in
  `docs/reference/page-body.md`; a kitchen-sink page with a hidden heading and a light and dark
  image; `CHANGELOG.md`. The docs build with `-W`.
- [x] T005 [US1] Real-world check: samueljennings.dev's FairDM and django-mvp pages rewritten and
  compared with `92046eb` at 390 and 1440 px, light and dark; the accessibility tree shows the
  heading, and Tab skips its `#` link.

## Review fixes

- [x] T008 [US1] A light/dark pair after a paragraph keeps its gap in both modes: only a pair that
  opens its block or follows a heading has no gap between its two versions (CSS-001).
- [x] T009 [US1] The reference gives the real reason to leave the logo unlinked (DOC-001).
