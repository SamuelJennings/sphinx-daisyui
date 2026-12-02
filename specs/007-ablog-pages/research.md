# Research

## Assumptions checked

Run before the specification gate, 2026-12-02, against ABlog 0.11.13 in samueljennings.dev's
environment.

- **The theme can take precedence over ABlog's templates.** ABlog's `builder_inited` inserts its
  template folder after the site's `templates_path` and before the theme's, unless the theme's
  configuration sets `ablog_inject_templates_after_theme`, in which case it goes after the theme.
  The theme can therefore ship `ablog/catalog.html` and `ablog/collection.html` and have them used,
  with a site's own still winning. How the theme declares this is for planning (Article X has a
  bearing, since `theme.toml` options are visible to sites).
- **The postlist has no template** (why it is out of scope under templates only). `ablog/post.py` `process_postlist` writes a
  `bullet_list` with classes `postlist` and `postlist-style-<style>`, one `list_item.ablog-post`
  per post, a `paragraph.ablog-post-title` holding the formatted line, and each excerpt node with
  `ablog-post-excerpt`.
- **The previous and next links are ABlog's own template, so the theme can override it.** `ablog/postnavy.html`, included by
  ABlog's `page.html`, writes `.ablog__prev-next` with `.ablog__prev`, `.ablog__spacer` and
  `.ablog__next`, and only for published posts with `post_show_prev_next` on.
- **The post information can be placed by name.** The theme's `components()` macro includes
  `components/<name>` or `<name>`, so `ablog/postcard.html` placed in `html_sidebars` or a
  component list resolves to ABlog's template.
- **ABlog supports the theme's Sphinx range.** ABlog 0.11.13 requires `sphinx>=7.0.0`; the theme
  supports 7.4 and later.

## Planning notes, answered

- **The look to port: adopted.** The site's two templates give the structure of each page: an
  `h1`, a jump-link navigation on catalogs, one section per group whose heading links to the
  group's page, one row per post with its title and a `<time>`. That structure is kept. The look
  comes from daisyUI's `list` / `list-row` (rows), `badge` (the count on a jump link), `btn`
  (the jump links and the previous and next links) and Tailwind's `text-base-content/70` for the
  muted date, in markup wrapped in the escape class so the page-body styles leave it alone. The
  site's wording ("All articles by date", "Nothing here yet") and its footer of links are dropped.
- **The real-world check: adopted**, at S7: samueljennings.dev built against this branch with its
  `_templates/ablog/` and its chip and previous-and-next styles removed.
- **After release: not this run's work.** It is a pull request on the site's repository.

## Template precedence

ABlog's `builder_inited` (ablog/__init__.py) inserts its template folder **before** the theme's
unless the theme's configuration answers `ablog_inject_templates_after_theme` with a true value.
That has two consequences:

1. The theme declares `ablog_inject_templates_after_theme = "true"` under `[options]` in
   `theme.toml`; it is the mechanism ABlog documents for "themes that support it out of the box".
   The site's `templates_path` still comes first, so a site's own `ablog/*.html` wins (FR-001).
2. ABlog's `page.html` is then shadowed by the `basic` theme's `page.html`, which the theme
   inherits. ABlog's `page.html` is what adds the Atom feed `<link>`, includes
   `ablog/postnavy.html` and writes the Disqus block. The theme therefore ships its own `page.html`
   that does all three when ABlog is loaded, and is the `basic` `page.html` otherwise (FR-005).

## Page-body styles

The page body is drawn inside `.daisy-sphinx-content`, whose rules underline links, mark list
items and space blocks. Markup inside an element with `daisy-sphinx-escape` is left out of those
rules (CONTEXT.md, escape class). The templates wrap their markup in it, so daisyUI's component
classes show as daisyUI draws them and no rule of the theme's is needed.

## Compiling the classes

`assets/theme.css` has `@source "../src/sphinx_daisyui/theme/daisyui"`, so every class written in
a template under it is compiled into the shipped stylesheet. `list`, `list-row`, `badge` and `btn`
are daisyUI 5.8.1 components (`node_modules/daisyui/components/`).

## Tests

CI runs the suite after `uv sync --locked` (the `dev` group), so ABlog joins the `dev` group, and
the `docs` group for the reference build. It is never a runtime dependency (Article VII). ABlog
0.11.13 builds samueljennings.dev on Sphinx 9.2; the test matrix exercises 7.4 to 9.2.

## What already exists

- ABlog's own templates for catalog, collection, prev/next and post information: **this repo's
  dependency (ABlog)**, overridden rather than rewritten from nothing; each override keeps ABlog's
  context variables and macros (`postlink`, `anchor`).
- Row, count, button looks: **daisyUI** (`list`, `list-row`, `badge`, `btn`), no new CSS.
- Keeping page-body styles off: **this repo**, the escape class.
- Message catalogue for fixed text: **this repo** (`_()` in templates, `locale/`).
- Theme `page.html` with ABlog's footer: **new code** (a template of about thirty lines), because
  the precedence switch shadows ABlog's.
- Test site with posts: **new code** (`tests/roots/test-ablog`).
