# Research

## Assumptions checked

Checked on 2026-12-15 against `main` (`6faa9ee`) and the prototype's documentation build.

- **The page translator writes every HTML-format build.** `install_translator` in `body.py` puts
  `PageBodyTranslator` in front of any builder whose format is `html`, so the eyebrow reaches
  `html`, `dirhtml` and the `json` bodies the README's page-body-only use reads.
- **The theme already finds a page's top-level section.** `SiteNavigation.section_doc` in
  `navigation.py` returns the top-level page holding the current one, through Sphinx's private
  `_get_toctree_ancestors`. It returns the page itself for a top-level page and `None` for the root
  and for pages in no toctree.
- **The header links name a section by its toctree entry.** `SiteNavigation.top_level` takes the
  text of the entry's link in the global toctree, so an explicit toctree title is what the reader
  sees in the navigation.
- **An unknown option word warns.** `check_modes` in `modes.py` warns once for an unknown
  `default_mode`; `ThemeOptions.flag` reads `False` and `"false"`.
- **The hidden heading is on `main`.** `daisy-hide-page-heading` on the article, set from
  `html_theme.hide_page_heading`, and the rules in `assets/content.css` keyed on `section > h1`,
  which the prototype widens to the heading group.
- **The prototype's pages** (port 8062): `typography` shows the reStructuredText field's text and
  `code` the Markdown front matter's, both without a link; `lists` and `reference/page` show their
  section linked to its index; `wide-page`, `index` and `reference/index` have none.
- **The prototype's hidden-heading page** writes the eyebrow with its link inside the hidden
  heading group, where nothing takes it out of the keyboard order (FR-009).
- **The eyebrow stays out of the page's name and the search index.** On the prototype the page's
  `<title>` is the title alone, and `searchindex.js` does not contain front-matter eyebrow text.

## Planning notes answered

- **(a) The private toctree function — adopted, through the navigation code.** Sphinx has no
  public function for a page's ancestors in the toctrees. `SiteNavigation.section_doc` already
  calls the private `_get_toctree_ancestors` and is the one place that does. The eyebrow asks
  `SiteNavigation` for the section instead, so the private call stays where it is. `section_doc`
  returns the section only when it is listed in the root page's toctree, so it answers the same
  pages as the prototype for every page the site navigation shows, and returns `None` for a page
  whose ancestor chain ends outside the root's own toctree, where the prototype would have named a
  top ancestor the header does not list. The name comes from the header link of the entry marked
  current, which is the text of the entry as the navigation writes it, so an explicit toctree title
  wins. `env.titles` would give the page's own title.
- **(b) A class — adopted.** `Eyebrows` in `eyebrow.py` holds the option, the metadata reader and
  the section lookup as methods of one subject (Article IX).
- **(c) Contrast — adopted, measured.** The default is `var(--daisy-text-muted)`, which the page's
  introduction already uses. Its ratio against the page surface in daisyUI's default light and dark
  themes is measured at the build and reported; if it falls under 4.5:1 the default becomes a
  stronger mix of `--color-base-content`.
- **(d) A hidden heading's eyebrow link — adopted.** The translator writes the section's name as
  plain text, with no link, when the page hides its heading, so nothing invisible takes focus and
  the text stays in the heading group for screen readers. A style rule cannot do this: hiding the
  link with `display: none` would also remove its text from assistive technology.
- **(e) Rules — confirmed.** Nothing in the README's scope or the constitution is contradicted by
  the plan.
- **(f) Unknown option word — adopted.** `check_eyebrow` warns once at builder start, as
  `check_modes` does.
- **(g) Off switch — adopted.** Only `false` (boolean or word, any case) and empty turn it off.

## What already exists

- Which top-level page holds a page: `SiteNavigation.section_doc` in this repo. Reused.
- The section's name as the navigation writes it: `SiteNavigation.top_level` in this repo.
  Reused through a new `SiteNavigation.section` method, which pairs the two.
- Reading a theme option as text: `ThemeOptions.text`. Reused.
- An unknown-word warning: `check_modes` is the pattern; `check_eyebrow` follows it (new code,
  same shape).
- Escaping text: `html.escape`, as `body.py` already does.
- Reading a page's hide-heading flag: `ThemeOptions(meta).flag("html_theme.hide_page_heading")` in
  `events.py`. Reused by the translator.
- The eyebrow's markup and styles: new code, ported from the prototype.
