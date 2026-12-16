# Prototype: sidebar rows, On this page marking, and index pages as groups

The record of the `prototype-sidebar-groups` branch. The branch is a reference and is never
merged; the changes below are rebuilt on `main` with tests.

## What it changes

### 1. A sidebar entry with pages below it is one row

Before, an entry's link and its toggle sat side by side, and the highlight of the current page
covered the link only. Now the link runs the full width of the row and the toggle sits inside its
end, so the highlight and the hover background cover both.

- The markup is unchanged; only `assets/frame.css` (the `.daisy-nav-branch` rules) moves the
  toggle into the link's grid cell and pads the link's end to leave room for it.
- Hovering the toggle lights the whole row and gives the toggle its own background, so it still
  reads as a separate target from the link.
- Contents lists written in a page (`toctree` in the body) use the same rules and get the same
  look.

Screens: http://devserver:8062/reference/index.html (current page with a toggle),
http://devserver:8062/kitchen-sink/deeper/second/index.html.

### 2. On this page marks the heading a link leads to

**Cause.** A jump to a heading stops where the page's `scroll-padding-top` (5rem) and the
heading's own `scroll-margin-top` (5rem) together put it: 160px from the top. The script counted
a heading as being read only once it was above a fixed 120px line, so after a jump the heading
above stayed marked until the reader scrolled a little further.

**Fix** (`static/scripts/page-toc.js`):

- The line is read from the styles in use: scroll padding plus the heading's scroll margin, plus
  12px of slack. A site that changes either offset stays in step.
- Following a link marks its own heading at once, including one too near the foot of the page to
  reach the line, until the reader scrolls by hand.

Where a jump stops (160px) is unchanged. The rebuild should decide whether the theme wants both
offsets: `frame.css` sets `scroll-padding-top` and `[id] { scroll-margin-top }`, and
`content.css` sets `scroll-margin-top` on headings again for sites that use the content styles
without the frame.

### 3. Index pages drawn as groups that open and close

An index page is a page with pages listed below it in a `toctree`. By default nothing changes. A
site can draw every index page as a group, and one page can choose for itself:

| Where | Setting | Effect |
|---|---|---|
| `conf.py` | `html_theme_options["sidebar_index_links"] = False` | Every index page is a group |
| A page's front matter | `sidebar_link: false` | This page is a group |
| A page's front matter | `sidebar_link: true` | This page stays a link when the option is `False` |

A group is one `<button>` the width of the row, with the chevron at its end where a toggle would
be. Pressing anywhere on it, or Enter or Space on it, opens and closes the pages below it. It
looks the same as a link row. When the page being read is the group page itself (reached by a
link from elsewhere), the group is drawn as the current entry, full width. Sphinx wraps the
current page's entry in a `<span class="current">` there. The span stays, since its class marks
the current entry for site styles and scripts; `frame.css` gives it `display: contents` so the
button stays a cell of the row. Keep this as the approach in the rebuild.

The page is still built and still opens at its address. Besides the sidebar:

- previous and next lead past a group page to the page beyond it;
- its breadcrumb names it without a link;
- the header links (`navbar-nav`) and the section eyebrow still link to it, since they lead to a
  section rather than list its pages.

Code: `src/sphinx_daisyui/groups.py` (which pages are groups; previous, next and breadcrumbs),
`navigation.py` (`NavigationMenu.replace_with_group`, `GROUP_HTML`, `SiteNavigation.groups`),
`events.py` (wiring), `theme.toml` (the option), `components/breadcrumbs.html`, `frame.css`
(`.daisy-nav-group*`). The existing toggle script opens and closes the group, as the button
carries `daisy-nav-toggle`.

Docs: the option in `docs/reference/options.md`, "Index pages in the sidebar" in
`docs/reference/page.md`. `docs/kitchen-sink/deeper/index.md` sets `sidebar_link: false`.
`scripts/variants.sh` adds a build at `/index-groups/` with the option off.

Screens:

- One page set by front matter: http://devserver:8062/kitchen-sink/deeper/third.html
  ("Deeper pages" is a group)
- Every index page a group: http://devserver:8062/index-groups/kitchen-sink/deeper/third.html
- A group page opened at its address: http://devserver:8062/index-groups/kitchen-sink/deeper/index.html

Both at 1400px and 390px (the drawer).

## The features

All three are changes to ways that exist, except the third, which is a new way for a developer to
configure the sidebar.

- **Index pages as groups** (new): a site developer turns index pages into sidebar groups, for the
  whole site or one page. Stories: set it for the site; set or unset it for one page; a reader
  opens and closes a group; reading straight through skips group pages.
- **One-row branch entries** (change to the existing sidebar look).
- **On this page marking after a jump** (defect).

## Decided on my own

- `sidebar_link` set on a page with nothing below it has no effect: a leaf must stay a link.
- Previous and next skip group pages, and breadcrumbs name them without a link, so nothing but an
  explicit link leads to a page the site has said readers don't need.
- Header links and the eyebrow still link to group pages.
- The option's name, `sidebar_index_links`, and the front matter key, `sidebar_link`, follow the
  theme's plain front matter keys (`eyebrow`) rather than `html_theme.*`.

## Faked or skipped

- No tests. Needed: which pages are groups for each combination of option and front matter; the
  group button's markup and `aria-expanded`; previous/next skipping a run of group pages and a
  group at either end; breadcrumbs; a group page with children hidden below `navigation_depth`
  (it is skipped by previous and next but still drawn as a link, since it has no visible
  children).
- `skip_groups` matches breadcrumbs to pages by position and gives up when the counts differ.
- `groups.py` calls `render_partial` for titles on every page that needs a replacement; the rebuild
  should cache it.
- The scroll spy's 600ms hold after a click is a guess at smooth scrolling's length.
