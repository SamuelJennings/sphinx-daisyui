# Implementation Plan: Show what a page belongs to above its title

**Branch**: `009-page-eyebrow` | **Spec**: `spec.md` | **Research**: `research.md`

## Summary

`page_eyebrow = "section"` and the front-matter key `eyebrow` give a page a short line above its
title. The page translator writes the line and the title as one `hgroup`. A new class decides what
the line says; the navigation code supplies the section; the page-body stylesheet draws it. The look
is carried across from the `prototype-page-eyebrow` branch, and the behaviour is rebuilt test-first.

## Technical context

Python 3.11+, Sphinx 7.4–9.2, Tailwind CSS 4 and daisyUI 5. Tests with pytest and `sphinx.testing`.
No new dependency.

## Constitution check

- **Article V (escaping).** Front-matter text is written with `markupsafe.escape`; nothing is interpreted.
- **Article VI (documented and changelogged).** Reference, README feature list and changelog are tasks.
- **Article IX (cohesion).** `eyebrow.py` holds one class, `Eyebrows`, not module functions.
- **Article X (options).** `page_eyebrow` is the theme's own option; an unknown value warns.
- **Article XI (tokens).** The default colour is a daisyUI token.
- **Article XIV (accessibility).** The link has a visible focus state; contrast is measured; a
  hidden heading keeps the text and drops the link.

## Design

### Files carried from the prototype, and where each lands

| Prototype file | Lands as |
|---|---|
| `assets/content.css` | The eyebrow's type and colour, the title group's spacing and the four `section > h1` selectors widened to the heading group, copied as they are; the `section > h1 .headerlink` rule widens to `section > :is(h1, hgroup) .headerlink`. |
| `src/sphinx_daisyui/body.py` | `open_eyebrow`, `is_page_title` and the closing `</hgroup>` in `depart_title`. `page_title_seen` becomes a class attribute. The link is left out when the page's heading is hidden. |
| `src/sphinx_daisyui/eyebrow.py` | Rebuilt as the class `Eyebrows`, without the ABlog source and without the private Sphinx import. |
| `theme.toml` | `page_eyebrow = ""`. |
| `docs/reference/page.md`, `docs/reference/options.md` | The eyebrow section and the option row, without ABlog or the `category` source value. |
| `docs/kitchen-sink/typography.rst`, `code.md`, `wide-page.md` and `docs/conf.py` | The eyebrow field, front matter, `eyebrow: false` and `"page_eyebrow": "section"`. `lists.md` needs no change: it shows the section. |

### The class (`eyebrow.py`)

`Eyebrow` is a frozen dataclass of `text` and `href` (empty for no link). `Eyebrows(builder, docname)`:

- `mode()` reads `theme_page_eyebrow` through `ThemeOptions.text` on the builder's theme options
  (`builder.theme.get_options(config.html_theme_options)`), lower-cased: `""` and `"false"` mean none,
  `"section"` the section, anything else is unknown.
- `eyebrow()` returns the page's eyebrow: the page's `eyebrow` metadata first, then the section when
  the mode is `section`, else none. Both parsers hand the value over as text: MyST gives `False` as
  `'False'` and an empty YAML value as `'null'`, reStructuredText gives the field's text. The reader
  therefore takes `false`, `null` (any case), `None` and an empty value as off. A page that must
  name a series "null" cannot, which narrows FR-005 and is recorded in `decisions.md`. The section
  eyebrow always carries its link; the translator decides whether to write it.
- `section()` builds `SiteNavigation(env, docname, builder, maxdepth=1, collapse=False,
  includehidden=True)` and returns its `section()`.
- `check_eyebrow(app)` is the `builder-inited` handler: warn once (type `daisyui`, subtype
  `eyebrow`) naming `page_eyebrow` and `section`, when the mode is unknown.

### The navigation (`navigation.py`)

`SiteNavigation.section()` returns `None` when any top-level entry's own link is the page (the page
is a section's page), otherwise the first top-level entry marked current, in header order, which is
the entry `section_menu` draws. The root page and a page in no toctree are current nowhere, so they
get `None`. It makes no private Sphinx call.

### The translator (`body.py`)

`visit_title` calls `open_eyebrow(node)` first. `open_eyebrow` returns unless the builder has a
current document and `is_page_title(node)` (the first title whose section is a child of the
document). It asks `Eyebrows` for the eyebrow; when there is one it writes
`<hgroup class="daisy-sphinx-title-group"><p class="daisy-sphinx-eyebrow">…</p>`, with the text
escaped (`markupsafe.escape`, as `body.py` imports it) and, for a section on a page that does not hide its heading, inside a link written with `self.starttag` so its address is escaped too.
It marks the node so `depart_title` closes `</hgroup>`. A page's hidden heading is read from its
metadata exactly as `events.py` reads it.

### Styles

`assets/content.css` takes the prototype's rules. `npm run build` recompiles the stylesheet. No
stylesheet test (testing standard §1): the look is checked by comparison with the prototype.

### Documentation

`docs/reference/page.md` ("The eyebrow"), `docs/reference/options.md` (`page_eyebrow`), the README
feature list, and `CHANGELOG.md` under Unreleased. The kitchen-sink pages show each case. The docs
build with `-W`.

## Tests

A test root `tests/roots/test-eyebrow/` with a front page, top-level pages, nested pages, an orphan,
a Markdown and a reStructuredText page with their own text, an `eyebrow: false` page, an empty one,
a hidden-heading page and a page with two top-level headings. Tests build it with the option unset,
`section` and an unknown word and read each page's markup, the warnings, the page `<title>`, the
search index and the navigation. A `-b json` build checks the eyebrow reaches the body. A unit test
covers `SiteNavigation.section`, including a top-level page also listed under another section. T003 asserts the test site builds with no warnings (SC-005). The page title, navigation and search index are asserted unchanged (FR-011); breadcrumbs, On this page and previous/next read data the translator never touches. FR-003 and FR-013 are code-structure rules checked at review. SC-001 and SC-003 are checked by eye in T006.
