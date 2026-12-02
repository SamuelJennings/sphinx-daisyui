# Research

## Assumptions checked

Run before the specification gate, 2026-12-02.

- **Page metadata reaches the theme.** `events.add_page_context` receives Sphinx's `context`,
  whose `meta` holds the file-wide metadata; the prototype read `html_theme.sidebar_secondary.remove`
  from there and samueljennings.dev's pages respond to it.
- **The theme already swaps images by mode, but only for the navbar logo.** `assets/frame.css`
  shows `daisy-logo-light` / `daisy-logo-dark` by mode; no rule exists for `only-light` or
  `only-dark` in a page.
- **The site's use.** The FairDM page built on `92046eb` writes its `h1`, then a
  `daisy-wordmark` block with a light and a dark image, then its introduction paragraph.
