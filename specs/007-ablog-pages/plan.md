# Implementation Plan: Draw ABlog's pages with the theme

**Branch**: `007-ablog-pages` | **Spec**: `spec.md` | **Research**: `research.md`

## Summary

The theme takes precedence over ABlog's templates through ABlog's own switch in `theme.toml`, and
ships six templates of its own under `theme/daisyui/`: `page.html` (ABlog's feed link, previous
and next and comments, when ABlog is loaded), `ablog/catalog.html`, `ablog/collection.html`,
`ablog/postnavy.html` and `ablog/postcard.html` (with the `ablog/postcard2.html` it includes). Each
draws with daisyUI component classes inside the escape class. No stylesheet changes, no Python
beyond what tests need.

## Technical context

Python 3.11+, Sphinx 7.4–9.2, ABlog 0.11 (dev and docs groups only), daisyUI 5.8.1, Tailwind 4,
pytest with `sphinx.testing`. Test site under `tests/roots/test-ablog/`.

## Constitution check

- **V (escaping)**: templates autoescape is off in Sphinx; every ABlog value printed goes through
  `|e`. Tests feed a title, tag and author with `<`, `&` and `"`.
- **VI (documentation)**: `docs/reference/page-body.md` gains ABlog under the supported
  extensions, naming the templates and how a site overrides one; `CHANGELOG.md` entry.
- **VII (dependencies)**: ABlog is in `dev` and `docs` only; `deptry` stays green because the
  package never imports it.
- **VIII (i18n)**: fixed text (`Draft`, `Previous`, `Next`, the empty message, the jump-link
  label) through `_()`.
- **X (own options)**: `ablog_inject_templates_after_theme` is ABlog's hook, not a theme setting a
  site configures. Declaring it in `[options]` makes it a key `html_theme_options` would accept and
  ignore, which Article X rules out; it is recorded as the one stated exception (decisions.md) and
  the reference says that setting it has no effect.
- **XI (tokens)**: daisyUI classes and `base-content` opacity only.
- **XIII (styles)**: overriding an extension's templates adds no markup for authors to write.
- **XIV (accessibility)**: the jump links are a `<nav>` named by `aria-label`; dates are `<time>`;
  daisyUI `btn` carries a visible focus state.

## Structure

```
src/sphinx_daisyui/theme/daisyui/
  theme.toml                       + ablog_inject_templates_after_theme
  page.html                        new
  ablog/catalog.html               new
  ablog/collection.html            new
  ablog/postnavy.html              new
  ablog/postcard.html              new
  ablog/postcard2.html             new
tests/roots/test-ablog/            new test site
tests/test_ablog.py                new
docs/reference/page-body.md        ABlog section
CHANGELOG.md, pyproject.toml (dev group), uv.lock
```

## Risks

- A site that loads ABlog and relied on ABlog's own templates being used sees the theme's instead.
  That is the feature.
- The theme's `page.html` must keep ABlog's Disqus block working for sites that use it; it is
  carried across from ABlog's template unchanged except for escaping.
