# Prototype: the eyebrow above a page title

A short line above a page's title naming what the page belongs to: its category, its section,
a series. Small, in capitals, in the muted text colour.

## The feature

One new way for a site author to work: **show what a page belongs to above its title.**

Stories:

1. A site sets `page_eyebrow = "section"` in `html_theme_options` and every page shows the
   top-level entry of the site navigation it sits under, linked to it. The front page and the
   top-level pages show none. `""` (the default) shows none.
2. An author sets `eyebrow: <text>` in a page's front matter (YAML front matter on a Markdown
   page, `:eyebrow:` as the first field of a reStructuredText page). It wins over the option.
3. An author turns it off on one page with `eyebrow: false`.
4. A site recolours it with `--daisy-sphinx-eyebrow`.

The ABlog integration, separate from the theme options: with ABlog loaded, a post shows its first
category, linked, unless its front matter sets `eyebrow`. `daisyui_ablog_eyebrow = False` in
`conf.py` turns that off for every post, and posts then follow `page_eyebrow` like any page.

Screens, on the dev server's docs build (port 8062), at 390px and 1440px, light and dark:

| Screen | Shows |
|---|---|
| `/kitchen-sink/typography.html` | Set in front matter (reStructuredText field), no link |
| `/kitchen-sink/code.html` | Set in front matter (Markdown), no link |
| `/kitchen-sink/lists.html` | From the section, linked to Kitchen sink |
| `/integrations/ablog/posts/layout-codes.html` | From the ABlog category, linked to Guides |
| `/kitchen-sink/wide-page.html` | Turned off with `eyebrow: false` |
| `/index.html`, `/reference/index.html` | None: front page and a top-level page |

## The look, file by file

| File | What it carries |
|---|---|
| `assets/content.css` | The eyebrow's type and colour, the title group's spacing, and the four selectors that read `section > h1` widened to `hgroup` (lead paragraph, hidden heading) |
| `src/sphinx_daisyui/body.py` | `open_eyebrow`, `is_page_title`, and the `</hgroup>` in `depart_title` |
| `src/sphinx_daisyui/eyebrow.py` | Where the text comes from: front matter, ABlog category, navigation section |
| `src/sphinx_daisyui/theme/daisyui/theme.toml` | `page_eyebrow = ""` |
| `src/sphinx_daisyui/__init__.py` | The `daisyui_ablog_eyebrow` config value |
| `docs/integrations/ablog/index.md` | The ABlog post eyebrow |
| `docs/reference/page.md`, `docs/reference/options.md` | The reference text |

## Decisions

- Markup is `<hgroup><p class="daisy-sphinx-eyebrow">…</p><h1>…</h1></hgroup>`, the HTML
  standard's element for a heading with a line that goes with it, so it is read as part of the
  heading.
- Front matter rather than a directive or role: it is data about the page, it sits with the
  page's other metadata, and the theme option can supply it for every page without edits.
- Muted, small capitals, letter-spaced, rather than the primary colour: it labels the page and
  must not compete with the title.
- Text set in front matter is plain; text the theme finds itself links to the category or
  section page.
- `section` skips the front page and top-level pages, where it would repeat the title.

## Faked or skipped

- No tests.
- ABlog post cards and listings do not show the eyebrow.
- `section` uses Sphinx's private `_get_toctree_ancestors`; the build should use the theme's own
  navigation code or a public API.
- On a page with `hide_page_heading`, the eyebrow is hidden with the title.

## Sam's decisions

- 2026-12-15: Two levels, global in `html_theme_options` and per page in front matter.
- 2026-12-15: ABlog is an add-on the theme styles, not part of the theme. The category eyebrow
  lives outside the theme options, in the ABlog integration with its own `conf.py` value.
- 2026-12-15: Front matter text needs no link for now.
