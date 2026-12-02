# Research

## Assumptions checked

Run before the specification gate, 2026-12-02.

- **The prototype builds and is in use.** samueljennings.dev on its `publish-articles` branch is
  built against `92046eb` and served on port 8064. Its home page carries
  `daisy-avatar-beside-title` and `data-no-secondary`; `career.md` and `education.md` use
  `timeline` with `:compact:`, `timeline-item` with `:name:` and `:badge:`; `index.md` and
  `expertise/index.md` set `html_theme.sidebar_secondary.remove: true`.
- **The lines the prototype edits still exist on main.** `assets/frame.css` still has the
  `minmax(var(--daisy-primary-width), 1fr)` wide-screen columns, `assets/content.css` the
  `> h1 + p` introduction rule, and `layout.html` the `max-w-[96rem]` navbar and `max-w-[46rem]`
  main column. The port applies to the same places after the #73 stylesheet split.
- **Page metadata reaches the theme.** `events.add_page_context` already receives Sphinx's
  `context`, whose `meta` holds the file-wide metadata MyST and reST write; the prototype reads
  the key from there and the site's two pages lose their sidebar.
