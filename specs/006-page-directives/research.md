# Research

## Assumptions checked

Run before the specification gate, 2026-12-02.

- **The prototype's timeline is in use.** samueljennings.dev on `publish-articles` is built against
  `92046eb` (port 8064). `career.md` and `education.md` use `timeline` with `:compact:` and
  `timeline-item` with `:name:` and `:badge:`.
- **daisyUI classes in the theme's sources are compiled.** `assets/theme.css` declares
  `@source "../src/sphinx_daisyui/*.py"`, so classes written in a directive's module reach the
  shipped stylesheet, as the prototype's timeline classes do.
- **daisyUI 5 has the list component.** `list` and `list-row` are daisyUI 5 classes; a row lays
  its children out as columns.
