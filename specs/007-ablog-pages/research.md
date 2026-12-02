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
