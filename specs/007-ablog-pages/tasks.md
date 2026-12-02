# Tasks: Draw ABlog's pages with the theme

## Phase 1: Foundation

- [ ] T001 Add `ablog>=0.11,<0.12` to the `dev` dependency group in `pyproject.toml` (the docs
  never load ABlog); `uv lock`; `uv run deptry .` stays green.
- [ ] T002 Create `tests/roots/test-ablog/`: `conf.py` loading `ablog` only, posts in reST with
  `.. post::` (myst-parser is not in the test environment): three published posts across two tags,
  two categories, two authors and two years, one with an `update`, one with a location and one with
  a language, one draft, one post with an `external_link`; a tag, a category, an author, a post
  title and `blog_title` holding `<`, `&` and `"`; a configured author with no posts;
  `ablog/postcard.html` in `html_sidebars`. A fixture clears ABlog's process-wide
  `ablog.blog.Blog._dict` before and after each build, so test sites do not leak into each other.
  A smoke test in `tests/test_ablog.py` builds it with warnings as errors.

## Phase 2: User Story 1 — a site author publishes a blog with ABlog (P1)

### Group 1

- [ ] T003 [US1] Test first: the theme's templates are used for catalog and collection pages
  (a marker only the theme's templates write), a site's own `ablog/collection.html` in
  `templates_path` wins (that override site has no draft, so its drafts page is the empty
  collection), and the existing suite passes unchanged, which shows a site without ABlog is
  unaffected.
- [ ] T004 [US1] `theme.toml`: `ablog_inject_templates_after_theme = "true"` under `[options]`.
- [ ] T005 [US1] `page.html`: extends `layout.html`; body block prints `body`; when `ablog` is in
  the context, keeps ABlog's whole `extrahead` (feed link and the Font Awesome stylesheet a site
  opts into) and `{% set fa = ablog.fontawesome %}`, includes `ablog/postnavy.html` for a post, and
  carries ABlog's Disqus block with its fixed text through `_()` and the script values through
  `|tojson`. Tests: a post has the feed link and previous/next; a non-post page has neither.
- [ ] T006 [US1] `ablog/catalog.html` and `ablog/collection.html` skeletons: ABlog's titles and
  headers as headings left in the page body; the escape class only on the jump-link navigation,
  the row lists and the previous/next wrapper, so headings keep the page-body look. Values escaped;
  test with the markup-character fixtures.
- [ ] T007 [US1] `ablog/postnavy.html`: previous and next as daisyUI `btn` links labelled with
  `_('Previous')` / `_('Next')` and the post titles; only the link that exists; none on a draft.
  If it is a `<nav>`, its name differs from the theme's own previous/next navigation. Escaping test.
- [ ] T008 [US1] `ablog/postcard.html` and `ablog/postcard2.html`: date, update, authors,
  locations, languages, categories, tags as a list; tags and categories as `badge` links. Test the
  sidebar render on a post, with escaping.
- [ ] T009 [US1] Message catalogue: new strings in `locale/`; test a page built with `language`
  set takes a translated string.
- [ ] T010 [US1] Docs: ABlog section in `docs/reference/page-body.md` (templates provided, how to
  override, the precedence hook and that a site does not set it); `CHANGELOG.md`.

## Phase 3: User Story 2 — a reader browses the articles (P1)

### Group 1

- [ ] T011 [US2] Test first, then build: catalog and collection rows as daisyUI `list` /
  `list-row`, title link and `<time datetime>` date muted with the existing `daisy-muted` class; a draft shows `Draft` with no
  `datetime`; an `external_link` post links to its address.
- [ ] T012 [US2] Catalog jump links: a `<nav aria-label>` with one `btn` link per non-empty group,
  the count in a `badge`, `href="#<group xref>"`; each group a section with that id whose heading
  links to the group's own page; empty groups skipped in both.
- [ ] T013 [US2] Narrow screens: each row stacks its date under the title (a responsive utility on
  the row); empty collection says so with `_()` text instead of an empty list.
- [ ] T014 [US2] Tests for the reader's behaviour above (structure, links, ids, `datetime`, names),
  never for styling class names.

## Phase 4: Verification

- [ ] T015 Walkthrough checks: samueljennings.dev built against this branch with its
  `_templates/ablog/` and chip and previous-and-next styles removed, compared with the
  `publish-articles` build (SC-001); a keyboard and screen-reader walk of the test site's ABlog
  pages (SC-004); dimmed text contrast on the default light and dark themes (US2 scenario 8).
