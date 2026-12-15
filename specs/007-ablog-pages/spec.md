# Feature Specification: Draw ABlog's pages with the theme

**Feature Branch**: `007-ablog-pages`

**Created**: 2026-12-02

**Status**: Draft

**Input**: Issue #79. The look comes from samueljennings.dev's `publish-articles` branch (pull
request SamuelJennings/samueljennings.dev#2): its `site/_templates/ablog/catalog.html` and
`collection.html`, and the look its "Chips" and `.ablog__prev-next` styles give.

**Goals**: none recorded yet. The repository has no `GOALS.md`, so this specification cites no
goal id.

**Depends on**: nothing open. It builds on the page frame (spec 001), delivered.

## Summary

A site that writes a blog with ABlog gets ABlog's templated pages drawn by the theme, with no
templates of its own: the tag, category, author and archive pages, the links to the previous and
next post, and the post information. A reader sees each article as one row, its title standing
out and its date beside it, the date dropping under the title on a phone. A tag or category index
opens with links that jump to each group and show how many articles it holds.

The theme does this with a few overrides of ABlog's templates whose markup uses daisyUI's own
semantic component classes, such as `list` and `list-row` for the article rows and `badge` for a
count. It adds no stylesheet rules for ABlog. Where the site's look and daisyUI's components
differ, daisyUI's components win: the look follows daisyUI, not the site's CSS.
What ABlog writes without a template, such as the `postlist` directive's list, is left as the
page-body styles already draw it.

ABlog joins sphinx-design and sphinx-copybutton as an extension the theme supports. The theme
never requires it: its templates take effect only when a site loads ABlog.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A site author publishes a blog with ABlog (Priority: P1)

A site author adds `ablog` to `extensions` and writes posts. They add no templates of their own.
ABlog's generated pages (the archive, and one page per tag, category, author, location, language
and year) come out drawn by the theme; each post ends with the links to the previous and next
post; and the post information (`ablog/postcard.html`), placed in a sidebar or component list, is
drawn with the theme's look.

**Why this priority**: it is the whole point of the feature; the reader's story follows from it.

**Independent Test**: build a test site with ABlog, several posts across tags, categories, authors
and years, and a draft; check that the theme's templates are the ones used for every page listed
above, and that a site's own template still wins. Build samueljennings.dev against this branch
with its own `_templates/ablog/` and its chip and previous-and-next styles removed, and compare
its archive pages and an article's footer with the `publish-articles` build.

**Acceptance Scenarios**:

1. **Given** a site with ABlog loaded and no templates of its own, **When** the site builds,
   **Then** every catalog page (tags, categories, authors, locations, languages, archive) and every
   collection page (one tag, category, author, year, all posts, drafts) is drawn from the theme's
   templates inside the theme's page.
2. **Given** a site that provides its own version of one of these templates in its
   `templates_path`, **When** the site builds, **Then** the site's own template is used.
3. **Given** a published post with a previous and a next post, **When** the site builds, **Then**
   the post ends with links to both, labelled as previous and next; the first and last posts carry
   only the link that exists, and a draft carries neither.
4. **Given** `ablog/postcard.html` placed in `html_sidebars` or a component list, **When** a post
   is built, **Then** its date, update, authors, locations, languages, categories and tags are
   drawn as a list in the theme's look.
5. **Given** a post title, tag, category or author name holding markup characters, **When** the
   site builds, **Then** it reaches the page escaped.
6. **Given** a site with `language` set, **When** the site builds, **Then** the fixed text the
   theme writes on these pages comes from the message catalogue where a translation exists.
7. **Given** a site that does not load ABlog, **When** the site builds, **Then** nothing in this
   feature changes its pages or warns.
8. **Given** the built documentation, **When** a site author reads the theme's reference, **Then**
   ABlog is listed as a supported extension, with the templates the theme provides and how to
   override one.

---

### User Story 2 - A reader browses the articles (Priority: P1)

A reader opens a tag, category, author or archive page. Each article is one row: its title, which
stands out and links to it, and its date beside it in muted text. On a phone each row's date drops
under its title. A tag or category index opens with one link per group, showing the group's name
and how many articles it holds; following one jumps to that group, whose heading links to the
group's own page. At the foot of an article the reader moves to the previous or next article.

**Why this priority**: the reader is who the rows and jump links are for; equal to the site
author's story, which is the same pages seen from the other side.

**Independent Test**: walk the test site's archive pages and a post in a browser at phone and
desktop widths, in light and dark mode, by keyboard and with a screen reader; compare with
samueljennings.dev's `publish-articles` build.

**Acceptance Scenarios**:

1. **Given** a catalog or collection page, **When** a reader views it on a wide screen, **Then**
   each article is one row with its title and its date, the title distinguished from the date.
2. **Given** the same page on a narrow screen, **When** a reader views it, **Then** each date sits
   under its title.
3. **Given** a tag or category index, **When** a reader views it, **Then** it opens with one link
   per group naming the group and its number of articles, and following a link brings that group
   into view.
4. **Given** a group on a catalog page, **When** a reader follows its heading, **Then** they reach
   the page listing only that group.
5. **Given** a draft in a list, **When** a reader views it, **Then** it is marked as a draft in
   place of a date.
6. **Given** a collection with no articles, **When** a reader opens it, **Then** the page says so
   rather than showing an empty list.
7. **Given** the article rows, the jump links and the previous and next links, **When** a reader
   moves through them by keyboard, **Then** each is reachable, shows its focus, and is announced
   by its text; the jump links are announced as a named navigation landmark (Article XIV).
8. **Given** any daisyUI theme in light or dark mode, **When** a reader views these pages,
   **Then** every colour comes from that theme, and dimmed text meets WCAG 2.2 AA contrast on the
   default light and dark themes (Articles XI and XIV).
9. **Given** a date in a row, **When** the page is built, **Then** it carries the machine-readable
   date.

---

### User Story 3 - A reader sees which category a post is filed under (Priority: P2)

A reader opens a post and sees its first category above its title, as a link to that category's
page. A site author who does not want this sets one value in `conf.py`. A post can set its own
line, or turn the line off, in its front matter, as any page can (spec 009).

**Why this priority**: it helps a reader find related posts, but the archive pages and the rest of
the blog read fully without it.

**Independent Test**: build a test site with ABlog and posts that have two categories, one
category and none, a post that sets its own `eyebrow` and a post that sets `eyebrow: false`,
beside a page that is not a post; build it with `daisyui_ablog_eyebrow` unset and set to `False`,
and check each page's markup. Build a site that does not load ABlog.

**Acceptance Scenarios**:

1. **Given** a site with ABlog loaded, **When** it builds, **Then** a post with categories has an
   eyebrow naming its first category, linked to that category's page, above its title.
2. **Given** a post whose front matter sets `eyebrow` to some text, or to `false`, **When** the
   site builds, **Then** the post shows that text, or no eyebrow, in place of its category.
3. **Given** `daisyui_ablog_eyebrow = False` in `conf.py`, **When** the site builds, **Then** no
   post shows its category, and each post follows the `page_eyebrow` theme option like any other
   page.
4. **Given** a post with no category, or a page that is not a post, **When** the site builds,
   **Then** the page follows the `page_eyebrow` theme option like any other page.
5. **Given** the pages ABlog writes (the archive, the tag, category and author pages) and the
   post information, **When** a reader views them, **Then** none shows an eyebrow.
6. **Given** a site that does not load ABlog, **When** it builds, **Then** it builds as before,
   and ABlog is never imported.

---

### Edge Cases

- A post with no date (a draft) shows "Draft" and carries no machine-readable date.
- A post with an `external_link` links to that address from every list.
- A catalog skips an empty group, both in the jump links and in the body.
- A very long title wraps within its row.
- ABlog's Font Awesome icons, when a site switches them on, sit in the previous and next links and
  the post information without breaking their layout.
- A post with several categories shows only the first, the one ABlog lists first.

## Requirements *(mandatory)*

### Functional Requirements

**Templates (US1)**

- **FR-001**: The theme MUST provide its own `ablog/catalog.html`, `ablog/collection.html`, the
  previous and next template, and the post information templates, used in place of ABlog's
  whenever a site loads ABlog. A site's own template of the same name MUST win over the theme's.
- **FR-002**: The theme's templates MUST draw every catalog and collection ABlog generates, using
  ABlog's own titles and headers, with no text or link specific to any one site.
- **FR-003**: The templates MUST draw with daisyUI's semantic component classes. A Tailwind
  utility MAY be used only for what no daisyUI component covers, such as stacking a row on a
  narrow screen. The feature MUST NOT add stylesheet rules for ABlog's markup.
- **FR-004**: Every value ABlog passes to the templates MUST reach the page escaped (Article V),
  and fixed text the theme writes MUST be in the message catalogue (Article VIII).
- **FR-005**: A site that does not load ABlog MUST build exactly as before.

**Reading (US2)**

- **FR-006**: Every catalog group and collection MUST be drawn as one row per article: the title,
  linked and distinguished, and the date, muted, beside it on a wide screen and under it on a
  narrow one.
- **FR-007**: A catalog page MUST open with a named navigation of links, one per non-empty group,
  each showing the group's name and number of articles and leading to the group on the page; each
  group's heading MUST link to its own collection page.
- **FR-008**: Each article's date MUST be marked up as a machine-readable date; a draft MUST be
  marked as such in place of a date.
- **FR-009**: Every link this feature draws MUST be reachable by keyboard and show a visible focus
  state (Article XIV).
- **FR-010**: Every colour MUST be a daisyUI token (Article XI).

**Across the feature**

- **FR-011**: ABlog MUST be listed as a supported extension in the theme's reference, the
  templates the theme provides named, and the change listed in `CHANGELOG.md` (Article VI). ABlog
  MUST NOT become a runtime requirement of the package (Article VII).
- **FR-012**: Once the theme ships this, samueljennings.dev MUST be able to drop its
  `_templates/ablog/` and its chip and previous-and-next styles and keep the same pages, links
  and information.

**The category above a post's title (US3)**

- **FR-013**: With ABlog loaded, a post that has a category MUST show its first category as the
  page's eyebrow (spec 009), linked to that category's page, unless its front matter sets
  `eyebrow`, which wins on a post as on any page, `eyebrow: false` included.
- **FR-014**: The `daisyui_ablog_eyebrow` value in `conf.py`, `True` by default, MUST turn this off
  for every post when it is `False`. Posts then follow the `page_eyebrow` theme option like any
  other page. It is a value of its own and not a theme option, since it belongs to the ABlog
  integration.
- **FR-015**: A post with no category and a page that is not a post MUST follow `page_eyebrow`.
  The pages ABlog writes from its templates, and the post information, MUST show no eyebrow.
- **FR-016**: The eyebrow's code MUST work with ABlog absent, and MUST NOT import ABlog unless the
  site has loaded it (FR-005, FR-011).

### Key Entities

- **Catalog**: an ABlog page listing every group of one kind (tags, categories, authors,
  archive), with jump links to each.
- **Collection**: an ABlog page listing the articles of one group.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: samueljennings.dev, built against this branch with its own `_templates/ablog/` and its
  "Chips" and `.ablog__prev-next` styles removed, shows a tag page, the tag and category indexes,
  the archive and an article's footer with the same structure, links and information as the
  `publish-articles` build (rows, jump links with counts, previous and next), at 390 and 1440
  pixels wide in light and dark mode. Details of the look follow daisyUI's components rather than
  the site's CSS, and the site-specific wording listed under Clarifications is gone.
- **SC-002**: The test site's build with ABlog loaded passes with warnings as errors.
- **SC-003**: No value from a post or ABlog's configuration reaches a built page unescaped.
- **SC-004**: Every ABlog page in the test site passes a keyboard and screen-reader walk.
- **SC-005**: Every post with a category in the test site shows it above its title, as a link that
  leads to that category's page, and no page ABlog writes from its templates shows one.

## Clarifications

### Session 2026-12-02

- Q: Templates and styles, or templates alone? → A: Templates alone (Sam): "a couple of template
  overrides that utilize daisyui standard classes that are already included with daisyui ...
  semantic daisyui class names in template overrides is the goal." The theme writes no custom
  styles for ABlog, and the look follows daisyUI's components. So the `postlist` directive, which ABlog writes as document markup rather than
  through a template, is out of scope and keeps the page-body styles' plain list. A site that
  wants rows there keeps styles of its own.
- Q: The site's templates carry its own wording ("All articles by date", "Nothing here yet") and a
  footer of links to its own pages. Does the theme keep them? → A: No. The theme's templates use
  ABlog's titles and headers and the theme's message catalogue, and carry no links to any one
  site's pages. A site that wants extra wording keeps a template of its own.
- Q: How many stories? → A: Two: the site author who publishes the blog, and the reader who browses
  it. Each kind of ABlog page is a scenario under those two.
- Q: Which of ABlog's sidebar templates are in scope? → A: The post information
  (`ablog/postcard.html` and the list it includes), as Sam named it. The tag cloud, recent posts,
  archives, categories and authors sidebars are out of scope.
- Q: Does ABlog become a dependency? → A: A test and documentation dependency only, as
  sphinx-design is.

### Session 2026-12-15

- Q: Is the category above a post's title a theme option? → A: No (Sam). It belongs to the ABlog
  integration, so its switch is a value of its own in `conf.py`, `daisyui_ablog_eyebrow`, on by
  default, and the theme must still work with ABlog absent. It builds on the eyebrow of spec 009
  rather than adding a second path.
- Q: Do post cards and listings show it? → A: No. Only the post's own page does.

## Assumptions

- ABlog 0.11 is the version supported, the one samueljennings.dev uses; it supports every Sphinx
  version the theme does.
- Out of scope: the `postlist` directive's list; removing samueljennings.dev's overrides, which is
  a separate pull request on that repository once the theme is released; the page directives
  (#78).
