# Prototype: open fixes that change what a reader sees

A reference branch, never merged. It shows, on the documentation site, each open issue whose fix
changes what a reader sees, so the fixes can be judged before they are built properly on `main`
in one pull request.

## What it covers

| Issue | What changes | Where to see it |
|---|---|---|
| 84 | A page can set `html_theme.sidebar_secondary.remove: true`. Its text takes the sidebar's column, and on a screen at least 80rem wide the layout is one centred block | `/kitchen-sink/wide-page.html`, and any page at 1600 px |
| 76 | A horizontal list (`hlist`) sits in a scroll region, and on a screen under 40rem its columns stack into one | `/kitchen-sink/lists.html#a-horizontal-list` at phone width |
| 56 | sphinx-design's highlight colours mix with `--color-base-content` instead of `black` | `/kitchen-sink/design.html`, light and dark |
| 49 | On this page lists the headings under every top-level heading, leaving out only the title | `/kitchen-sink/two-top-headings.html` |
| 41 | An upper-case letter in any position keeps its area in place, as the reference says | `/layouts/Hhh-lpr-fff/`, `/layouts/Lhh-lpr-lff/` |
| 52 | `navbar-nav` placed in `html_sidebars` draws the header links as the narrow-screen drawer's menu, with More opening in place rather than as a dropdown | `/header-links-in-sidebar/` |
| 43 | `secondary_sidebar_items` given as a dictionary picks components by page pattern, as `html_sidebars` does | `/secondary-by-page/kitchen-sink/lists.html` (none) and `/secondary-by-page/kitchen-sink/tables.html` (page-toc and source link) |
| 58 | ArrowUp with nothing chosen picks the last search result | the search dialog |
| 61 | Typing clears the chosen search result at once | the search dialog |
| 59 | Version names in the banner are written as given | `/versions/banner/` |
| 60 | No banner when the build has no `version_match` | `/versions/no-match/` |

Issue 50 (`navigation_depth = 0` lists every level) is built here but has nothing to show on this
site: no toctree on it sets a `:maxdepth:` smaller than its depth. A test covers it in the build.

## The look

| File | What it carries | Lands in `main` at |
|---|---|---|
| `assets/frame.css` | the centred wide layout, the wider text column without a secondary sidebar |
| `src/sphinx_daisyui/theme/daisyui/components/sections-menu.html` | the header links as a menu down a sidebar, shared by the drawer and by `navbar-nav` placed in a sidebar | same path | same path |
| `assets/content.css` | the text column's width variable, the stacking horizontal list, the highlight colours | same path |
| `src/sphinx_daisyui/theme/daisyui/layout.html` | `data-no-secondary`, the navbar without its own max width, the text column's width | same path |

Screens to compare, at 390 px and 1600 px: every address in the table above.

## Not part of the build

The kitchen-sink pages `wide-page.md` and `two-top-headings.md`, the hlist section in `lists.md`,
the extra builds in `scripts/variants.sh` and the switches in `docs/conf.py` exist to show the
changes. The build adds the two pages and the hlist section to the kitchen sink, and the rest
becomes tests.

## Decided on my own

- A horizontal list stacks into one column on a phone rather than scrolling sideways in its box.
- Header links drawn in a sidebar use the drawer's menu, so More opens in place.
- The highlight colours mix with `--color-base-content`, so in dark mode a highlight is lighter.
- Layout case: any position, as the reference and Quasar read it.
- `navigation_depth = 0` lists every level, as the reference already promises.
- A dictionary of `secondary_sidebar_items` follows Sphinx's `html_sidebars` rule: a pattern
  without a wildcard wins, otherwise the first matching pattern.
- The version banner stays hidden without `version_match`.

## Decisions

- 2026-12-11, Sam: More in a sidebar opens and closes in place like the site navigation, never as a dropdown.
