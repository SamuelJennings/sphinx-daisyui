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
