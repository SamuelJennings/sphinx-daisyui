# The page

What the theme leaves on every page for a site's own CSS and scripts to read.

## Widths

Three custom properties set the width of the page's columns. They are set on the `.daisy-layout` element, so a site
changes one by setting it again on that element in a stylesheet listed in `html_css_files`.

| Property | Default | Sets |
|---|---|---|
| `--daisy-primary-width` | `18rem` | The width of the primary sidebar |
| `--daisy-main-width` | `54rem` | The width of the page |
| `--daisy-secondary-width` | `15rem` | The width of the secondary sidebar |

For example, `_static/custom.css` can set the primary sidebar to 16rem:

```css
.daisy-layout {
  --daisy-primary-width: 16rem;
}
```

`conf.py` then lists the stylesheet:

```python
html_css_files = ["custom.css"]
```

## The eyebrow

A short line above a page's title naming what the page belongs to: its category, its section,
a series. It is set in two places:

- **For every page**, in `conf.py`, with the [`page_eyebrow`](options.md#page-eyebrow) theme
  option.
- **For one page**, with the `eyebrow` key in its front matter. This wins over the option.

A Markdown page sets it in the front matter at the top of the file:

```md
---
eyebrow: Field notes
---

# Ten days on the glacier
```

A reStructuredText page sets it in a field at the very top, before the title:

```rst
:eyebrow: Field notes

Ten days on the glacier
=======================
```

The text is plain: it is not parsed as Markdown or reStructuredText and it has no link.

When a page sets none, `page_eyebrow = "section"` fills it in with the page's section of the
site, the top-level entry of the site navigation the page sits under, as a link to that entry.
The front page, the top-level pages and a page in no toctree get none. With ABlog loaded, a
post shows its first category instead, as [its integration describes](../integrations/ablog/index.md#the-category-above-a-posts-title). `eyebrow: false` turns it
off on one page, whatever the option says, and so does an empty `eyebrow` or the word `null`:

```md
---
eyebrow: false
---
```

YAML reads an unquoted `No`, `Off` or `Yes` as a true or false value, so quote a line that is
one of those words: `eyebrow: "No"`.

The eyebrow and the title are written as one `hgroup`, so a screen reader reads the line as part
of the heading rather than as a paragraph of the page:

```html
<hgroup class="daisy-sphinx-title-group">
  <p class="daisy-sphinx-eyebrow"><a href="index.html">Reference</a></p>
  <h1>The page</h1>
</hgroup>
```

A page without an eyebrow keeps its plain `h1`. A page that
[hides its heading](page-body.md#a-page-without-a-visible-heading) keeps the eyebrow's text for screen
readers, but the text has no link, so nothing invisible takes keyboard focus.

The eyebrow is drawn small, in capitals, in the muted text colour. The custom property
`--daisy-sphinx-eyebrow` sets its colour, for example the primary colour:

```css
.daisy-sphinx-eyebrow {
  --daisy-sphinx-eyebrow: var(--color-primary);
}
```

## Attributes on the body

The `<body>` element carries five attributes that the theme's scripts read and a site's scripts
may read too.

| Attribute | Holds |
|---|---|
| `data-daisy-root` | The path from the page to the site's root, such as `./` or `../` |
| `data-daisy-suffix` | The file suffix of the pages, such as `.html` |
| `data-daisy-link-suffix` | The suffix that links to pages use, such as `.html` |
| `data-daisy-builder` | The name of the builder that wrote the page, such as `html` |
| `data-daisy-page` | The page's name, such as `index` or `guide/install` |

## Attributes on the root element

The `<html>` element carries six attributes that describe the colour the page is drawn in. The
theme sets them before the page is first drawn, so a site's stylesheet can rely on them and no
page flashes the wrong colours. A site's own stylesheets and scripts may read them. They are not
a place to write: the theme's script owns them.

| Attribute | Holds |
|---|---|
| `data-theme` | The daisyUI theme the page is drawn with, such as `light` or `dracula` |
| `data-mode` | `light` or `dark`: which of the two the page is drawn in |
| `data-mode-choice` | The reader's choice: `auto`, `light`, `dark` or `theme` for a theme picked by name |
| `data-light-theme` | The theme the light mode draws, from `light_theme` |
| `data-dark-theme` | The theme the dark mode draws, from `dark_theme` |
| `data-default-mode` | The starting mode: `auto`, `light` or `dark`, from `default_mode` |

`data-mode` follows the theme in use. A theme picked by name counts as dark when its colour scheme
is dark. Style something differently in dark mode by keying on it:

```css
html[data-mode="dark"] .diagram {
  filter: invert(1);
}
```

## Translated text

The theme's own text is translatable. Setting `language` in `conf.py` selects the translation, and
Sphinx reads the theme's messages from the `sphinx` domain with the rest of its own. The catalogue
template ships in the package at `sphinx_daisyui/locale/sphinx.pot`.

## Index pages in the sidebar

An index page, a page with pages listed below it in a `toctree`, is drawn in the sidebar as a
link with a toggle at its end. Many index pages hold nothing but a title and the list of the
pages below them, and a reader gains nothing by opening one. Such a page can be drawn as a group
instead: one row that opens and closes the pages below it wherever it is pressed.

- **For every index page**, in `conf.py`, with the
  [`sidebar_index_links`](options.md#sidebar-index-links) theme option set to `False`.
- **For one page**, with the `sidebar_link` key in its front matter. This wins over the option,
  either way.

````md
---
sidebar_link: false
---

# Field notes

```{toctree}
glacier
moraine
```
````

A group page is still built. A link to it from another page still works, and its address still
opens it. Only the sidebar stops linking to it: previous and next lead past it, and its
breadcrumb names it without a link. `sidebar_link` on a page with nothing below it has no effect.
