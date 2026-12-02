# Tasks: Draw ABlog's pages with the theme

## Phase 1: Foundation

- [ ] T001 Add `ablog>=0.11,<0.12` to the `dev` and `docs` dependency groups in `pyproject.toml`;
  `uv lock`; `uv run deptry .` stays green.
- [ ] T002 Create `tests/roots/test-ablog/`: `conf.py` loading `ablog` and `myst_parser`, three
  published posts across two tags, two categories, two authors and two years, one draft, one post
  with an `external_link`, one tag whose name and one post title holding `<`, `&` and `"`;
  `ablog/postcard.html` in `html_sidebars`. A smoke test in `tests/test_ablog.py` builds it with
  warnings as errors.

## Phase 2: User Story 1 — a site author publishes a blog with ABlog (P1)

### Group 1

- [ ] T003 [US1] Test first: the theme's templates are used for catalog and collection pages
  (a marker only the theme's templates write), a site's own `ablog/collection.html` in
  `templates_path` wins, and a site without ABlog builds byte-identical pages to before.
- [ ] T004 [US1] `theme.toml`: `ablog_inject_templates_after_theme = "true"` under `[options]`.
- [ ] T005 [US1] `page.html`: extends `layout.html`; body block prints `body`; when `ablog` is in
  the context, adds the Atom feed link in `extrahead`, includes `ablog/postnavy.html` for a post,
  and carries ABlog's Disqus block with every value escaped. Tests: a post has the feed link and
  previous/next; a non-post page has neither; a site without ABlog renders as before.
- [ ] T006 [US1] `ablog/catalog.html` and `ablog/collection.html` skeletons in the escape class,
  ABlog's titles and headers, values escaped. Test with the markup-character fixtures.
- [ ] T007 [US1] `ablog/postnavy.html`: previous and next as daisyUI `btn` links labelled with
  `_('Previous')` / `_('Next')` and the post titles; only the link that exists; none on a draft.
- [ ] T008 [US1] `ablog/postcard.html` and `ablog/postcard2.html`: date, update, authors,
  locations, languages, categories, tags as a list; tags and categories as `badge` links. Test the
  sidebar render on a post.
- [ ] T009 [US1] Message catalogue: new strings in `locale/`; test a page built with `language`
  set takes a translated string.
- [ ] T010 [US1] Docs: ABlog section in `docs/reference/page-body.md` (templates provided, how to
  override, the precedence hook and that a site does not set it); `CHANGELOG.md`.

## Phase 3: User Story 2 — a reader browses the articles (P1)

### Group 1

- [ ] T011 [US2] Test first, then build: catalog and collection rows as daisyUI `list` /
  `list-row`, title link and `<time datetime>` muted date; a draft shows `Draft` with no
  `datetime`; an `external_link` post links to its address.
- [ ] T012 [US2] Catalog jump links: a `<nav aria-label>` with one `btn` link per non-empty group,
  the count in a `badge`, `href="#<group xref>"`; each group a section with that id whose heading
  links to the group's own page; empty groups skipped in both.
- [ ] T013 [US2] Narrow screens: each row stacks its date under the title (a responsive utility on
  the row); empty collection says so with `_()` text instead of an empty list.
- [ ] T014 [US2] Tests for the reader's markup above, and the escape class around every template's
  markup so the page-body styles do not restyle it.
