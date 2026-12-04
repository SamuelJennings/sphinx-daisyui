# Tasks: A page without a visible heading

## Phase 1: Foundation

- [ ] T001 Create `tests/roots/test-hide-heading/` (theme by `html_theme`, `myst_parser`; pages
  `rst-true.rst`, `myst-yes.md`, `one.rst`, `off.rst`, `plain.rst`, `headless.rst`) and a smoke test
  in `tests/test_templates/test_hide_heading.py` that builds it with warnings as errors.

## Phase 2: User Story 1 — a site author heads a page with something other than its title (P1)

### Group 1 — the metadata, the page and the styles

- [ ] T002 [US1] Test first: the article carries `daisy-hide-page-heading` on exactly the three true pages;
  every page keeps its `h1`, `<title>` and navigation entry. Then the context flag in `events.py`
  (through `ThemeOptions.flag`), and the class in `layout.html`.
- [ ] T003 [US1] The rules in `assets/content.css` (hidden heading, its link not displayed, the
  introduction selector, the pair margin) and `assets/frame.css` (the mode rules widened, the
  empty-`src` rule left logo-only); `npm run build`. No stylesheet test (testing standard §1); the
  styles are checked in T005 and the browser pass.

### Group 2 — documentation and the real-world check

- [ ] T004 [US1] Docs: "Hiding the page heading" and the two classes in
  `docs/reference/page-body.md`; a kitchen-sink page with a hidden heading and a light and dark
  image; `CHANGELOG.md`. The docs build with `-W`.
- [ ] T005 [US1] Real-world check: samueljennings.dev's FairDM and django-mvp pages rewritten and
  compared with `92046eb` at 390 and 1440 px, light and dark; the accessibility tree shows the
  heading, and Tab skips its `#` link.
