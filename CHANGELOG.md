# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[semantic versioning](https://semver.org/).

## [Unreleased]

<!-- scriv-insert-here -->

## [v0.6.1] - 2026-12-28

### Changed

- A draft pull request, and one that changes only documentation or a release, no longer runs the test suite. A change to the code or its configuration still does. A failure of the tests on `main` opens an issue, and a lock file conflict between `main` and an open pull request is resolved automatically.

## [v0.6.0] - 2026-12-16

### Added

- An index page can be drawn in the sidebar as a group that opens and closes the pages below it
  wherever it is pressed, instead of as a link. Set the `sidebar_index_links` theme option to
  `False` for every index page, or `sidebar_link: false` in one page's front matter;
  `sidebar_link: true` keeps a page a link when the option is off. The page is still built, and
  previous and next lead past it.

### Changed

- A sidebar entry's toggle sits inside the end of the entry, so the link and its toggle are
  highlighted as one row.

### Fixed

- Following a link in On this page marks that link's heading, not the one above it.

## [v0.5.0] - 2026-12-15

### Added

- A page can show an eyebrow, a short line above its title. Set `eyebrow` in a page's front
  matter, or in a reStructuredText field at the top of the file, or set the `page_eyebrow` theme
  option to `section` to show the top-level section of the site navigation the page sits under.
  `eyebrow: false` turns it off on one page. `--daisy-sphinx-eyebrow` sets its colour.
- With ABlog loaded, a post shows its first category above its title, linked to the category's
  page, unless its front matter sets `eyebrow`. Set `daisyui_ablog_eyebrow = False` in `conf.py`
  to turn this off for every post; posts then follow `page_eyebrow` like any other page.

## [v0.4.0] - 2026-12-11

### Added

- A page can drop its secondary sidebar with the file-wide metadata
  `html_theme.sidebar_secondary.remove: true`. Its text then takes the sidebar's column, and on a
  screen at least 80rem wide the whole layout sits as one centred block, with the navbar's ends
  lined up with the sidebars' edges.
- `secondary_sidebar_items` accepts a dictionary of page name patterns to component lists, read as
  Sphinx reads `html_sidebars`.
- `navbar-nav` placed in `html_sidebars`, `primary_sidebar_end` or `secondary_sidebar_items` draws
  the header links as a menu down the sidebar, with More opening in place. Sidebar names in
  `html_sidebars` may be written without `.html`.
- The build warns when the version switcher has a `json_url` and no `version_match`.

### Changed

- On screens at least 80rem wide every page now sits as one centred block.
- An upper-case letter in any position an area holds keeps it in view, so `Hhh lpr fff` has a
  sticky header and `Lhh lpr lff` a sticky primary sidebar, as the reference says. The reference
  describes the default layout's footer as running under the page and the secondary sidebar.
- The sphinx-design highlight colours mix with the theme's text colour instead of black.
- The site's menu is built only on a page whose template prints it.

### Fixed

- On this page lists the headings under every top-level heading, leaving out only the title.
- `navigation_depth` of zero lists every level of the navigation, whatever a toctree's own
  `:maxdepth:` says.
- A horizontal list scrolls inside its own region, and its columns stack into one on a phone, so
  it no longer makes the page scroll sideways.
- A `layout` that is not text is quoted as written in the build's error.
- The Pygments line-number rules stay under the selector of the mode they belong to.
- The heading links of a page with a `contents` list are named for screen readers.
- In the search dialog, ArrowUp with nothing chosen picks the last result, and typing forgets the
  chosen result at once, so Enter cannot open a result from the previous words.
- Version names in the warning banner are written as the file gives them, and a build with no
  `version_match` shows no banner.

## [v0.3.1] - 2026-12-11

### Fixed

- With `navbar-nav` in `navbar_center`, the sidebar keeps the captions of the current section's
  toctrees and shows each toctree's pages under its caption. It used to draw them all as one
  list with no captions.
- On a narrow screen the navigation drawer scrolls as one list. The Sections list scrolls with the
  page menu below it, and only the drawer's head, with the close button and the items from
  `navbar_end`, stays in view.
- The drawer's Sections list matches the header: the links in the header's menu sit in a
  collapsible group with the menu's name, open when it holds the current section.

## [v0.3.0] - 2026-12-04

### Added

- A page can hide its heading with the file-wide metadata `html_theme.hide_page_heading: true`
  and stand a logo or anything else in its place. The heading stays for screen readers, the
  browser tab, the navigation and links, and the first paragraph after its stand-in is drawn as
  the page's introduction.
- The classes `only-light` and `only-dark` show an image or any block in one mode only.
- Component directives: a page can draw daisyUI's timeline with the `timeline` and
  `timeline-item` directives, its list with `list` and `list-row`, and its badge with the `badge`
  role, in reStructuredText or MyST. A timeline item's `:name:` is a label that `{ref}` links to by
  the item's title. Anything a timeline or list does not hold is left out with a warning.
- ABlog's generated pages are drawn by the theme with daisyUI's own components: each index
  opens with links to its groups and each post is a row with its title and date, a post ends
  with links to the previous and next post, and `ablog/postcard.html` draws a post's date,
  authors, categories and tags. A site using ABlog needs no templates of its own. ABlog's
  group pages now list titles only, without each post's excerpt, and its `blog_archive_titles`
  setting has no effect.

### Fixed

- An image given a width, height or scale, which Sphinx links to its full size, keeps its gap
  to the blocks around it.

## [v0.2.0] - 2026-11-22

### Added

- The page-body styles ship on their own as `_static/styles/sphinx-daisyui-content.css`, for a
  site that already loads daisyUI 5 and shows the pages inside its own, and the
  `--daisy-sphinx-max-width` and `--daisy-sphinx-page-bg` custom properties that fit them to it.

### Fixed

- A JSON or pickle build (`sphinx-build -b json`) with the theme no longer stops with
  `Object of type LayoutCode is not JSON serializable`.

### Changed

- The package is marked beta on PyPI, and its project links point at the documentation site.

## [v0.1.0] - 2026-11-17

### Added

- A documentation page for a site moving from Furo or pydata-sphinx-theme, listing which option
  of this theme does what each of theirs did.
- Edit and view links: the `source_repository`, `source_branch`, `source_directory` and
  `top_of_page_buttons` options, which draw edit and view buttons beside the breadcrumbs for
  GitHub, GitLab and Bitbucket repositories, and the `edit-this-page` component.
- Icon links: the `icon_links` and `icon_links_label` options and the `navbar-icon-links`
  component, which link a site's accounts as bundled icons or images in the navbar or the
  footer, and a build-time warning for an unknown icon name.
- A version switcher, drawn by the `version-switcher` component from a `switcher.json` file, the
  `switcher`, `check_switcher` and `show_version_warning_banner` options, and a build-time
  warning when the file cannot be used.
- A search dialog, opened by the `search-button-field` component or by Ctrl+K, ⌘K or `/`,
  that lists pages, sections and API names as the reader types, and the `search_bar_text`,
  `disable_search` and `search_as_you_type` options.
- The `light_theme`, `dark_theme`, `default_mode` and `theme_picker` options, and the
  `theme-switcher` component, which lets a reader choose light, dark, the system's setting or a
  theme by name.
- The `daisyui` HTML theme, registered with Sphinx, with its stylesheet compiled from Tailwind
  CSS 4 and daisyUI 5 and shipped in the package.
- The `layout` option, which arranges the header, sidebars, page and footer with one code, and
  thirteen component lists that fill them, with the `copyright`, `sphinx-version`,
  `theme-version`, `last-updated` and `navbar-logo` components.
- The reader's page: a drawer for the navigation on narrow windows, a sticky header, a skip link,
  and text that translates with Sphinx's `language` setting.
- The brand: a logo for each colour mode and an optional name, set with the `logo` option
  or Sphinx's `html_logo`.
- Previous and next links at the end of each page, the `show_prev_next` option, a back to top
  button, the `back_to_top_button` option, and the `navigation_with_keys` option, which turns on
  Sphinx's arrow-key navigation.
- An announcement banner across every page, set with the `announcement` option as text, HTML or
  an address to fetch, and the `sticky_banners` option, which keeps it with the header.
- The site navigation in the primary sidebar, with a toggle for each entry that has children and
  the current page marked, and breadcrumbs above each page that lead from the front page to it.
- The `navbar-nav` component, which draws the site's top-level sections and the `external_links`
  as header links, with a menu for those past `header_links_before_dropdown` named by
  `header_dropdown_text`, the `navbar_align` option, the sections at the head of the drawer, and a
  primary sidebar that lists only the current section when it is in `navbar_center`.
- The page body's styles: headings, text, lists, quotes, admonitions and version notes with
  their icons, code, tables, figures, equations, API entries and the sphinx-design and
  sphinx-copybutton markup, drawn from daisyUI's tokens in every theme and mode, with wide tables
  and display equations in focusable scroll regions.
- The `page-toc` component, which lists the headings of the page under On this page and marks
  the one being read, a closed disclosure with the same list above the page on narrow windows,
  and the `show_toc_level` option.
- The `pygments_light_style` and `pygments_dark_style` options, which give code a Pygments style for each
  colour mode, and documentation of the `daisy-sphinx-escape` class, which leaves raw HTML to daisyUI's
  own styles, and of the daisyUI components compiled in for it.

### Fixed

- `show_toc_level` set to `2` now keeps the second level of headings listed in On this page at
  all times. The levels were counted one too low, so `1` and `2` drew the same list.
