# The page body

What the theme draws inside the page: the content Sphinx writes between the breadcrumbs and the
previous and next links. A site does nothing to turn this on. The styles follow the daisyUI
theme in use and its light and dark modes.

The [kitchen sink](../kitchen-sink/index.md) shows every block below, in the theme.

## What the theme draws

| Block | Includes |
|---|---|
| Headings and inline text | Headings with their permalinks, emphasis, inline code, links, keyboard keys and abbreviations |
| Lists | Bulleted, numbered, definition, field and option lists, and task lists |
| Quotes | Block quotes, pull quotes and their attributions, and epigraphs |
| Admonitions | Every admonition kind, each with its own colour and icon, and the version notes (added, changed, deprecated and removed) |
| Code | Literal blocks with Pygments highlighting, line numbers, emphasised lines and captions, and inline code |
| Tables | Simple, grid and list tables, with their captions |
| Figures and pictures | Images, figures with captions, and the footnotes and citations that refer to them |
| Equations | Inline and display math, with equation numbers |
| API entries | The entries autodoc writes for modules, classes, functions, methods and attributes |

## Extensions the styles cover

The theme styles the markup these extensions write:

- **MyST** for Markdown pages, including task lists, definition lists and admonitions in colon
  fences.
- **autodoc** for the API entries.
- **sphinx-design** for grids, cards, tabs, dropdowns, badges and buttons. Its colours follow the
  daisyUI theme.
- **sphinx-copybutton** for the copy button on a code block. The button appears when the pointer is
  over the block or when it has keyboard focus.

The theme requires neither sphinx-design nor sphinx-copybutton. Their styles apply when a site loads
them, and a site that does not load them is not changed.

## ABlog

The theme draws the pages [ABlog](https://ablog.readthedocs.io) generates with daisyUI's own
components. Add `ablog` to `extensions` and write posts; a site adds no templates of its own.

| ABlog template | What the theme draws |
|---|---|
| `ablog/catalog.html` | An index (tags, categories, authors, locations, languages, the archive): a row of links to each group, with the number of posts in it, then each group under a heading that links to its own page |
| `ablog/collection.html` | One group (a tag, a category, an author, a year, every post, the drafts): its posts |
| `ablog/postnavy.html` | The links to the previous and next post, at the foot of a published post |
| `ablog/postcard.html` | A post's date, and its authors, locations, languages, categories and tags as badges. Place it in `html_sidebars` or a component list, such as `secondary_sidebar_items` |
| `ablog/postcard2.html` | The rows of that information, for a template of your own to include in a list |

On the index and group pages each post is one row: its title, linked, its categories under it,
and its date in muted text beside it, or under it on a narrow screen. A draft says so in place
of a date. A group page lists titles only, never a post's excerpt, so ABlog's
`blog_archive_titles` setting has no effect; a site that wants excerpts there writes its own
`ablog/collection.html`. A group page ends with links to every post and to the tag and category
indexes.

The theme writes ABlog's feed link and Font Awesome link into the page head, as ABlog does. With
Font Awesome switched on, the previous and next links and the post information carry its icons.
A post's Disqus thread appears when both `disqus_shortname` and `blog_baseurl` are set.

To draw one of these yourself, put a template of the same name, such as
`_templates/ablog/collection.html`, in your `templates_path`. Yours is used in place of the
theme's. ABlog's postlist, the list its `postlist` directive writes into a page, is not drawn by
the theme.

A post also shows its first category above its title, as the page's [eyebrow](page.md#the-eyebrow).
Set `daisyui_ablog_eyebrow = False` in `conf.py` to turn that off for every post.

The theme does not require ABlog. It sets the `ablog_inject_templates_after_theme` option, which
ABlog reads to put its own templates after the theme's. Setting that option in
`html_theme_options` has no effect.

## A page without a secondary sidebar

Set `html_theme.sidebar_secondary.remove` to `true` in the page's file-wide metadata. The page has
no secondary sidebar, and its text takes the sidebar's column. On a screen at least 80rem wide
the layout sits as one centred block, as wide as its three columns.

```markdown
---
html_theme.sidebar_secondary.remove: true
---

# A wide page
```

`true`, `yes`, `on` and `1` remove it; any other value, or none, leaves it. A site can set the
width of the text column with the custom property `--daisy-sphinx-max-width`.

## A page without a visible heading

A page can stand something else, such as a logo, a figure or a card, where its heading would be.
Set `html_theme.hide_page_heading` in the page's file-wide metadata, then write what goes in its
place under the heading. `true`, `yes`, `on` and `1` hide the heading; any other value, or none,
leaves it shown.

The heading stays in the page. Screen readers announce it, and the browser tab, the navigation,
the breadcrumbs and links to the page still name the page by it. A link to the top of the page
still lands. Only its `#` link is left out, so that nothing hidden takes keyboard focus. The first
paragraph after what stands in for the heading is drawn as the page's introduction, as it is under
a visible heading.

A page with no heading is unchanged by the setting.

### Light and dark versions

An image, or any block, with the class `only-light` is shown only in light mode, and one with
`only-dark` only in dark mode. They follow the reader's choice the way the navbar logo does,
including the system setting when the reader chose neither. Put the two versions one after the
other and they take the same place on the page.

These classes come with the theme's frame, so the page-body styles used outside the theme (below)
do not show or hide either version.

A logo in place of the heading, in reStructuredText:

```rst
:html_theme.hide_page_heading: true

FairDM
======

.. image:: /_static/fairdm-light.svg
   :alt: FairDM
   :class: only-light

.. image:: /_static/fairdm-dark.svg
   :alt: FairDM
   :class: only-dark

A framework for research data portals.
```

In MyST, the metadata is the page's front matter:

````md
---
html_theme.hide_page_heading: true
---

# FairDM

```{image} /_static/fairdm-light.svg
:alt: FairDM
:class: only-light
```

```{image} /_static/fairdm-dark.svg
:alt: FairDM
:class: only-dark
```

A framework for research data portals.
````

Leave the logo unlinked. A link given with `:target:` does not carry the image's class, so the
link around the version for the other mode stays in the page: the keyboard stops on it with
nothing to see or announce, and the version shown sits lower in one mode than in the other.

## Component directives

Some of daisyUI's components have nothing in Sphinx that draws them. The theme gives each of
those a directive or role named after it, so a page can draw the component in reStructuredText or
MyST without raw HTML. Each one is drawn with daisyUI's own classes, inside the escape class, so it
follows the daisyUI theme in use in light and dark. The directives exist whenever a site sets
`html_theme = "daisyui"`; nothing goes in `extensions`. The
[kitchen sink](../kitchen-sink/component-directives.md) shows each one.

The directives belong to the HTML builders (`html`, `dirhtml`, `singlehtml`), which load the
theme. Other builders, such as `linkcheck`, `text`, `gettext`, `latex` and `epub`, do not load
it, so they report the directives as unknown, and listing `sphinx_daisyui` in `extensions` does
not make them work there.

| daisyUI component | Written as | Options |
|---|---|---|
| [Timeline](https://daisyui.com/components/timeline/) | `timeline` directive holding `timeline-item` directives | timeline: `:compact:`; item: its title (the argument), `:date:`, `:place:`, `:badge:`, `:name:` |
| [List](https://daisyui.com/components/list/) | `list` directive holding `list-row` directives | none; a row holds its content |
| [Badge](https://daisyui.com/components/badge/) | `badge` role | its text |

A timeline or list holds only its own parts. Anything else written inside one is left out with a
warning naming its file and line, and so is a timeline or list with nothing in it, or a
`timeline-item` or `list-row` written outside one. Comments are left out without a warning.

### Timeline

Events in order along a line, each with a title, an optional date, place and badge, and a body of
ordinary content. On a wide screen the items alternate sides of the line; with `:compact:`, and
always on a narrow screen, they sit on one side.

````md
```{timeline}
:compact:

:::{timeline-item} Postdoctoral researcher
:name: postdoc
:date: 2022 to now
:place: Potsdam
:badge: Current

What the work is about, with [a link](https://example.org).
:::

:::{timeline-item} PhD, Geophysics
:date: 2018 to 2021
:place: Adelaide
:::
```
````

```rst
.. timeline::
   :compact:

   .. timeline-item:: Postdoctoral researcher
      :name: postdoc
      :date: 2022 to now
      :place: Potsdam
      :badge: Current

      What the work is about, with `a link <https://example.org>`_.

   .. timeline-item:: PhD, Geophysics
      :date: 2018 to 2021
      :place: Adelaide
```

An item's `:name:` is a label: `` {ref}`postdoc` `` (or `` :ref:`postdoc` ``) links to the item from
any page and shows its title. Give the item a `:name:` rather than writing a `(label)=` or
`.. _label:` target before it, because a target inside a timeline is not an item and is left out.

### List

Rows laid out in columns. Each top-level part of a row's content (a paragraph, a list, a
badge) is one column. The first is as wide as its content, and the second takes the width
that is left.

````md
```{list}
:::{list-row}
**sphinx-daisyui**

A Sphinx theme drawn with daisyUI.

{badge}`New`
:::

:::{list-row}
**daisyUI**

Component classes for Tailwind CSS.
:::
```
````

```rst
.. list::

   .. list-row::

      **sphinx-daisyui**

      A Sphinx theme drawn with daisyUI.

      :badge:`New`

   .. list-row::

      **daisyUI**

      Component classes for Tailwind CSS.
```

### Badge

A word or two drawn as a badge inside a line of text: `` {badge}`New` `` in MyST, or
`` :badge:`New` `` in reStructuredText. A badge with no text draws nothing.

## Scroll regions

A table or a display equation that is wider than the page scrolls inside its own region, so the
page never scrolls sideways.

- A table sits in a region named by its caption, or named "Table" when it has none. A table inside
  another table is part of the outer table's region.
- A horizontal list (`hlist`) sits in a region named "List", like an outermost table. On a screen
  narrower than 40rem its columns stack into one.
- A display equation's notation sits in a region named by its number, or named "Equation" when it
  has none. The number stays outside the region, so it does not scroll away from the equation.

Each region is exposed to assistive technology with the `region` role and takes keyboard focus, so
a reader without a pointer can scroll it with the arrow keys.

## Supported browsers

The page-body styles use CSS `@scope`. They work in Chrome 118, Safari 17.4 and Firefox 146, and
in later versions of each. A browser without `@scope` does not draw the page body: the content is still there and
readable, but without the theme's styles.

## Raw HTML and the escape class

The page-body styles draw what Sphinx writes. Raw HTML written with daisyUI's own classes is
drawn by daisyUI, so wrap it in an element with the class `daisy-sphinx-escape`. The page-body
styles leave everything inside that element alone.

```html
<div class="daisy-sphinx-escape">
  <ul class="menu bg-base-200 rounded-box w-56">
    <li><a>Overview</a></li>
    <li><a>Settings</a></li>
  </ul>
</div>
```

- The class works inside an admonition, a table and a list. The element around it keeps the
  page-body styles, and only what is inside it is left alone.
- It works on an element written with reStructuredText's `class` directive, and on a
  `container` directive that names it:

  ```rst
  .. container:: daisy-sphinx-escape

     .. raw:: html

        <button class="btn btn-primary">Subscribe</button>
  ```

### daisyUI components compiled in

The theme's stylesheet holds the daisyUI components the page needs, and Tailwind leaves out any
class that nothing in the theme uses. These components are compiled in, so raw HTML inside
the escape class can use them:

- `mockup-browser` and `mockup-browser-toolbar`
- `input`, `input-sm` and `input-error`
- `join` and `join-item`
- `btn-xs` and `btn-active`
- `badge`, `badge-primary` and `badge-outline`
- `kbd` and `kbd-sm`
- `fieldset`, `fieldset-legend` and `label`
- `text-error`
- `validator`

The theme's own components bring the classes they use, such as `btn` and `menu`.

## The page-body styles outside the theme

A site that already loads daisyUI 5 can show the theme's pages inside a page of its own, for
example a Django site that renders the `.fjson` files of `sphinx-build -b json`. The page-body
styles ship on their own for that, without a second copy of Tailwind and daisyUI. Any HTML build
with `html_theme = "daisyui"`, the JSON builder included, writes them to
`_static/styles/sphinx-daisyui-content.css`. Inside the installed package the file is
`sphinx_daisyui/theme/daisyui/static/styles/sphinx-daisyui-content.css`.

The file reads only daisyUI's tokens and Tailwind's fonts, which the host page already has. To use
it:

1. Link the stylesheet from the page that shows the body.
2. Put the class `daisy-sphinx-content` on the element that holds the page body.
3. Put the class `daisy-sphinx-escape` on any of your own markup inside that element, so the
   page-body styles leave it alone and it keeps your site's look.

```html
<link rel="stylesheet" href="/static/docs/_static/styles/sphinx-daisyui-content.css">

<article class="daisy-sphinx-content">
  {{ body }}
  <div class="daisy-sphinx-escape">…your own markup…</div>
</article>
```

Two custom properties fit the styles to the host. Set them on the page-body element or on any
element around it.

| Property | Default | What it sets |
|---|---|---|
| `--daisy-sphinx-max-width` | `46rem` | The width of the reading column. |
| `--daisy-sphinx-page-bg` | `var(--color-base-100)` | The surface the page sits on. Highlighted quotes and API signatures are drawn a shade darker than it. |

```css
.docs-page {
  --daisy-sphinx-max-width: 40rem;
  --daisy-sphinx-page-bg: var(--color-base-200);
}
```

The theme's site navigation draws a contents list that a page holds (a `toctree` in the page), so
the page-body styles leave everything inside `.toctree-wrapper` alone. A host draws those lists with
its own styles.

## Code highlighting

By default the theme draws code with its own token colours, which follow the daisyUI theme. A
site that prefers a Pygments style sets one for each mode, in
[`pygments_light_style` and `pygments_dark_style`](options.md#pygments-styles):

```python
html_theme_options = {
    "pygments_light_style": "friendly",
    "pygments_dark_style": "monokai",
}
```

A mode with a style shows the style's colours and none of the theme's. A mode without one keeps
the theme's token colours.
