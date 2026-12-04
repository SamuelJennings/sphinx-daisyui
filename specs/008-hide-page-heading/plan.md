# Implementation Plan: A page without a visible heading

**Branch**: `008-hide-page-heading` | **Spec**: `spec.md` | **Research**: `research.md`

## Summary

A page sets `html_theme.hide_page_heading` in its file-wide metadata. The theme reads it in the
page context, puts `daisy-hide-page-heading` on the page's `<article class="daisy-sphinx-content">`,
and the body's stylesheet hides that page's `h1` visually, keeps it for screen readers, and draws
the first paragraph of the top section as the introduction. Two classes, `only-light` and
`only-dark`, show a block in one mode only, by the rules that already swap the navbar logo.

## Technical context

Python 3.11+, Sphinx 7.4–9.2, Tailwind CSS 4 and daisyUI 5. Tests with pytest and
`sphinx.testing`. No new dependency.

## Constitution check

- **Article X (names from pydata-sphinx-theme where it has them).** `only-light` and `only-dark`
  are its names. The `html_theme.` prefix on the key follows its `html_theme.sidebar_secondary.remove`.
- **Article XIII (directives only for daisyUI's components).** No directive is added.
- **Article XIV (accessibility).** The heading stays in the accessibility tree; its focusable link
  is not displayed, so nothing invisible takes focus.
- **Article VI (documented and changelogged).** Reference and changelog entries are tasks.

## Design

### Reading the metadata (`events.py`)

`add_page_context` sets `daisy["hide_page_heading"]` to
`ThemeOptions(context.get("meta") or {}).flag("html_theme.hide_page_heading")`. `flag` already
reads the theme options' true and false words (`true`, `1`, `yes`, `on` in any case, and a real
boolean) and is tested in `tests/test_options.py`, so no new reader is written. Index pages have no
`meta` and read false.

### The page (`layout.html`)

`<article class="daisy-sphinx-content{% if d.hide_page_heading %} daisy-hide-page-heading{% endif %}">`.

### Styles

In `assets/content.css`, inside the body's `@scope`:

- `:scope.daisy-hide-page-heading > section > h1` gets the visually-hidden declarations
  (absolute, 1px by 1px, `margin: -1px`, `overflow: hidden`, `clip-path: inset(50%)`,
  `white-space: nowrap`), and its `.headerlink` is `display: none`.
- The introduction rule gains `:scope.daisy-hide-page-heading > section > h1 ~ p:first-of-type`
  beside `h1 + p`, in both places it is written (the wide and the narrow container).
- `:scope :is(.only-light, .only-dark) + :is(.only-light, .only-dark)` gets `margin-top: 0`.

In `assets/frame.css`, the four logo rules widen to `:is(.daisy-logo-light, .only-light)` and
`:is(.daisy-logo-dark, .only-dark)`; the empty-`src` rule stays logo-only. So the classes follow the reader's mode on any page and in any
part of it.

- An image Sphinx links to its full size (it was given a width, height or scale) is wrapped in
  `a.image-reference`, an inline element the flow rule does not know, so the block after it lost
  its gap. The link is drawn as a block of the image's width and joins the flow rule, centred
  where its image or figure is; a link around an image floated left or right is left inline.
  samueljennings.dev's logos carry `:height:`, so the feature needs this (D8).

The mode rules in `frame.css` carry `!important`, so no body rule giving a block a display can
bring the other mode's version back (D9).

### Documentation

- `docs/reference/page-body.md`: a "Hiding the page heading" section, with the key, its values,
  what stays (tab, navigation, breadcrumbs, links, screen readers), and a light and dark logo in
  reStructuredText and MyST; and the two classes.
- The kitchen sink gets a page whose heading is hidden, with a light and dark image.
- `CHANGELOG.md`, Unreleased/Added.

## Tests

`tests/roots/test-hide-heading/`, selecting the theme by `html_theme`, with MyST: a page hiding its
heading in reStructuredText (`true`), one in MyST (`yes`), one with `1`, one with `false`, one
without the key, and one with no heading at all.

- The article carries `daisy-hide-page-heading` on the three true pages, not on the others or on
  the index pages. Every page keeps its `h1`, its `<title>` and its entry in the navigation.
- The styles are not tested (`docs/contributing/standards/testing.md` §1): the real-world check
  and the browser pass look at them.
- The site builds with warnings as errors.

The documentation's example logo is not linked: a `:target:` wraps the image in a link, and the
paragraph under it then loses its gap.

The stand-alone `sphinx-daisyui-content.css` (the body styles for a site not using the theme) gets
the hidden-heading and introduction rules with the body, but not the mode rules, which live with
the frame. The reference says so.

## Real-world check

samueljennings.dev's `site/projects/fair-dm.md` and `django-mvp.md` rewritten from `{wordmark}` to
the metadata and two `image` directives, built against this branch, compared with their build on
`92046eb` at 390 and 1440 px in light and dark. A screen-reader walk (the accessibility tree in
headless Chrome) shows the heading, and Tab skips the hidden heading's `#` link.

## Risks

- **A page that already has `meta` values.** Only the one key is read; others are left alone.
- **Pages without an `h1`.** The selectors require one, so nothing changes (Edge case 1).
