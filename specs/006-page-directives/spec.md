# Feature Specification: Timelines, page avatars, and pages without the right sidebar

**Feature Branch**: `006-page-directives`

**Created**: 2026-12-02

**Status**: Draft

**Input**: Issue #78, built from the accepted prototype on the `prototype-timeline` branch (nine
commits from 2026-11-18, ending at `92046eb`). samueljennings.dev is built on that commit and is
the working example of everything here.

**Goals**: none recorded yet. The repository has no `GOALS.md`, so this specification cites no
goal id.

**Depends on**: nothing open. It builds on the page frame (spec 001) and the page-body styles
(spec 003), both delivered.

## Summary

A site author writes a page's events as a timeline, heads a page with a portrait beside its title,
and lets a single page give up its secondary sidebar so the text takes
the room. Each is drawn as a daisyUI component, so it follows every daisyUI theme in light and
dark.

These are the first directives the theme registers. Article XIII is amended in this feature to
allow a directive only when it draws one of daisyUI's own components (timeline, avatar), for which
Sphinx and the supported extensions write no markup. A directive that is not a daisyUI component
stays out of the theme. The page-body styles still never restyle what another extension writes.

The prototype also has a `wordmark` directive, a logo drawn in place of the page title. It is not a
daisyUI component, so it is left out of this feature and does not reach main. samueljennings.dev
uses it on two pages (`projects/fair-dm.md`, `projects/django-mvp.md`); before that site moves to
the release that carries this feature, it draws those logos itself, in its own sources: an image
in place of the title, with the title kept in the page for the browser tab, the navigation and
screen readers. The theme's introduction rule no longer recognises a wordmark, so the paragraph
under the site's logo takes its look from the site too.

The same pull request changes how every page sits on a wide screen: the layout becomes one
centred block as wide as its three columns, so the navbar's ends line up with the sidebars' edges.
That is a change to the page frame, recorded in spec 001 rather than as a story here.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A site author lists events on a timeline (Priority: P1)

A site author writes a `timeline` directive holding one `timeline-item` directive per event: a
career, a degree, a release history. Each item's argument is its title. It can carry a `:date:`,
a `:place:`, a `:badge:` and a `:name:`, and its content is ordinary page content: paragraphs,
lists, links. Another page links to an item by its name with `{ref}`, as to any labelled section.
The items alternate sides of the line on a wide screen. With `:compact:` they all sit on one side,
and on a narrow screen they always do.

**Why this priority**: the timeline is the largest part of the prototype, and two pages of
samueljennings.dev (career, education) are built from it.

**Independent Test**: build a test site with timelines of one and several items, every option
set and unset, and a second page that links to a named item; check the built list, the link and
the side each item sits on. Compare the career and education pages of samueljennings.dev built on
this branch against the same pages built on `92046eb`.

**Acceptance Scenarios**:

1. **Given** a `timeline` holding several `timeline-item` directives, **When** the site builds,
   **Then** the page carries the items as one list, in the order written, joined by a line with a
   marker on it for each item.
2. **Given** an item with a date, a place and a badge, **When** the site builds, **Then** its
   date, title, place and badge are drawn with it, and any of them left out is simply absent.
3. **Given** an item whose content has paragraphs, a list and links, **When** the site builds,
   **Then** that content is drawn under the item's title, with the list marked and the links
   recognisable as links.
4. **Given** an item with `:name:` and a `{ref}` to that name on another page, **When** the site
   builds, **Then** the link leads to that item, and following it brings the item into view.
5. **Given** a timeline without `:compact:`, **When** a reader views it on a wide screen, **Then**
   the items alternate sides of the line; on a narrow screen they sit on one side.
6. **Given** a timeline with `:compact:`, **When** a reader views it at any width, **Then** every
   item sits on the same side of the line.
7. **Given** content inside a `timeline` that is not a `timeline-item`, **When** the site builds,
   **Then** it is left out of the timeline, and the build warns naming the file and line.
8. **Given** a title, date, place or badge holding markup characters, **When** the site builds,
   **Then** it reaches the page as text, escaped.
9. **Given** a screen reader, **When** it reaches a timeline, **Then** it is announced as a list
   of items, the decorative markers are hidden from it, and each item's title is read with it.

---

### User Story 2 - A site author heads a page with an avatar (Priority: P2)

A site author puts a portrait or a logo at the head of a page. The `avatar` directive draws an
image in daisyUI's avatar component, with a `:shape:` of circle (the default), rounded or square, a
`:size:` and an `:alt:` text. With `:beside-title:` it sits beside the page title and the
paragraph under it, centred on them; with `:beside-title: title` it sits beside the title alone and
the paragraph runs under both. On a narrow screen the avatar stacks above the title. A `:dark:`
image is drawn instead in dark mode.

**Why this priority**: it gives a site a home page with a face or a brand on it, and
samueljennings.dev's home page uses the avatar beside its title.

**Independent Test**: build a test site with an avatar in each shape and each placement, with and
without a dark image, on pages at the top of the site and two folders deep;
check the image addresses, the alternative text and the page structure. Walk the home page of
samueljennings.dev against `92046eb` at phone, tablet and desktop widths, in light and dark.

**Acceptance Scenarios**:

1. **Given** an `avatar` with an image path, **When** the site builds, **Then** the page shows
   that image in an avatar frame of the shape and size given, and the image address is right from
   a page at any depth.
2. **Given** an `avatar` with `:beside-title:`, **When** a reader views the page on a wide screen,
   **Then** the avatar sits to the left of the title and the paragraph under it; on a narrow
   screen it sits above them.
3. **Given** an `avatar` with `:beside-title: title`, **When** a reader views the page, **Then**
   the avatar sits beside the title alone, and the paragraph after the title runs under both.
4. **Given** a page whose first paragraph follows the title and an avatar beside it, **When** a
   reader views it, **Then** that paragraph is drawn as the page's introduction, as it is under a
   plain title.
5. **Given** an avatar with `:dark:`, **When** a reader switches between light and dark
   mode, **Then** the image for that mode is the one shown, and the other is not.
6. **Given** an avatar with `:alt:`, **When** a screen reader reaches it, **Then** the text is
   read; with no `:alt:` the image is read as decoration.
7. **Given** an image path that names no file the site copies, **When** the site builds, **Then**
   the build warns, naming the file, the line and the path.
8. **Given** an image address starting with a scheme such as `https://`, **When** the site builds,
   **Then** it is used as given.
9. **Given** a path, size or alternative text holding markup characters, **When** the site
   builds, **Then** each reaches the page escaped.

---

### User Story 3 - A site author drops a page's secondary sidebar (Priority: P3)

A site author sets the file-wide metadata `html_theme.sidebar_secondary.remove: true` on a page
that needs no On this page list, such as a home page. That page is built without the secondary
sidebar, and its text takes the column the sidebar would have used. Every page that has no
secondary sidebar for another reason (an index page, an empty `secondary_sidebar_items`) is
widened the same way.

**Why this priority**: it is what lets the home page and section landing pages of
samueljennings.dev use the full width; smaller than the other two.

**Independent Test**: build a test site with one page that sets the metadata and one that does
not, and check which pages carry the secondary sidebar and how wide their text may grow.

**Acceptance Scenarios**:

1. **Given** a page with `html_theme.sidebar_secondary.remove: true` (or `yes`, or `1`), **When**
   the site builds, **Then** that page has no secondary sidebar, and every other page keeps its
   own.
2. **Given** a page with no secondary sidebar, **When** a reader views it on a wide screen,
   **Then** its text may grow into the sidebar's column, and the page stays centred.
3. **Given** the metadata set to `false`, or not set, **When** the site builds, **Then** the page
   keeps its secondary sidebar.
4. **Given** a page that keeps its secondary sidebar, **When** a reader views it, **Then** its
   text is no wider than before this feature.

---

### Edge Cases

- A `timeline` with no items draws nothing, and warns.
- A `timeline` with one item draws no line above or below it.
- Two `timeline-item` directives with the same `:name:` give Sphinx's own duplicate-label warning.
- An `avatar` with `:beside-title:` that is not right after the page title is drawn as a plain
  avatar where it is written.
- A `:shape:` or `:beside-title:` value outside its choices stops the directive with Sphinx's own
  error naming the allowed values.
- An avatar inside an element with the escape class is drawn the same way.

## Requirements *(mandatory)*

### Functional Requirements

**Timeline (US1)**

- **FR-001**: The theme MUST register a `timeline` directive with an optional `:compact:` flag,
  and a `timeline-item` directive whose argument is the item's title, with optional `:date:`,
  `:place:`, `:badge:` and `:name:`, and a body of page content.
- **FR-002**: A timeline MUST be drawn as daisyUI's vertical timeline, as a list with one entry per
  item, its markers hidden from screen readers (Article XIV).
- **FR-003**: Items MUST alternate sides on a wide screen and sit on one side on a narrow screen,
  or at every width with `:compact:`.
- **FR-004**: An item's `:name:` MUST work as a Sphinx label, so `{ref}` and `:ref:` reach the
  item from any page.
- **FR-005**: Content inside a `timeline` that is not a `timeline-item` MUST be left out with a
  build warning naming its location.

**Avatar (US2)**

- **FR-006**: The theme MUST register an `avatar` directive whose argument is an image, with
  optional `:alt:`, `:size:`, `:shape:` (`circle`, `rounded`, `square`), `:dark:` and
  `:beside-title:` (empty for the title and the paragraph under it, `title` for the title alone).
- **FR-007**: The avatar MUST be drawn with daisyUI's `avatar` component classes.
- **FR-008**: An image with a `:dark:` partner MUST be shown only in light mode, and its partner
  only in dark mode, following the reader's mode as the logo does.
- **FR-009**: An image path MUST resolve from a page at any depth; a path that names no file the
  site copies MUST warn with its location.
- **FR-010**: The paragraph after a page title MUST be drawn as the page's introduction whether
  the title stands alone or has an avatar beside it.

**Pages without the secondary sidebar (US3)**

- **FR-011**: A page whose file-wide metadata sets `html_theme.sidebar_secondary.remove` to a true
  value MUST be built without the secondary sidebar.
- **FR-012**: A page without the secondary sidebar, for any reason, MUST let its text take the
  sidebar's column on a wide screen. A page with the sidebar MUST keep today's text width.

**Page frame change (recorded in spec 001)**

- **FR-013**: On a wide screen the layout MUST be one centred block as wide as its three columns,
  with the navbar spanning the same width.

**Across the feature**

- **FR-014**: Every value a site author writes into these directives MUST reach the page escaped
  (Article V).
- **FR-015**: Everything these directives draw MUST take its colours from daisyUI tokens
  (Article XI), and the classes they need MUST be compiled into the shipped stylesheet (Article
  XII).
- **FR-016**: Article XIII MUST be amended to permit a directive only when it draws one of
  daisyUI's own components that Sphinx has no markup for, and `CONTEXT.md` MUST define timeline,
  timeline item and avatar.
- **FR-019**: The prototype's `wordmark` directive MUST NOT be ported. The theme's reference MUST
  NOT document it, and the release notes MUST say that a site using it from the prototype draws its
  logo in its own sources instead.
- **FR-017**: Each directive, its options and the metadata key MUST be documented in the theme's
  reference with an example, and listed in `CHANGELOG.md` (Article VI).
- **FR-018**: The directive names, option names and the classes samueljennings.dev uses
  (`daisy-avatar-beside-title`) MUST be those of the prototype, so the site builds unchanged.

### Key Entities

- **Timeline**: an ordered list of timeline items, alternating or compact.
- **Timeline item**: a title, an optional date, place, badge and name, and a body.
- **Avatar**: an image (and an optional dark-mode image) in a shaped frame, optionally placed
  beside the page title.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: samueljennings.dev, built against this branch with no change to its sources other
  than its two wordmarks, shows its home, career and education pages the same as when built on
  `92046eb`, side by side at 390,
  1100 and 1600 pixels wide in light and dark mode.
- **SC-002**: A `{ref}` to every named timeline item in the test sites resolves without a warning.
- **SC-003**: No value written into these directives reaches a built page unescaped.
- **SC-004**: Every timeline and avatar in the test sites passes a screen-reader and
  keyboard walk: lists announced as lists, decorative images silent, titles present.

## Clarifications

### Session 2026-12-02

- Q: The prototype adds directives, which Article XIII forbids. Amend the article, or ship them as
  a separate extension a site opts into? → A: Amend the article (Sam). The theme registers the
  directives itself, but only those that directly draw a daisyUI component: timeline and avatar
  qualify, the wordmark does not and is dropped (Sam: "happy building and supporting custom
  directives but ONLY if they directly relate to daisyui components").
- Q: samueljennings.dev uses the wordmark on two project pages. What happens to them? → A: The site
  replaces them in its own sources before moving to the release: the logo as an image in place of
  the title, the title kept for screen readers. That is a change on the site's repository, in the
  same pull request that moves it to the release.
- Q: How many stories? → A: Three, one per thing a site author sets out to do. Centring the page
  on wide screens is a change to the page frame and is recorded in spec 001, not as a story.
- Q: The metadata key is pydata-sphinx-theme's. Does Article X allow it? → A: Yes. Article X takes
  pydata-sphinx-theme's name where it has one for the same setting, and this is that setting.
- Q: What happens to content in a `timeline` that is not an item? → A: The prototype drops it
  silently. The spec keeps dropping it, and adds a warning so the loss shows in the build log.
- Q: What does an image path that names no file do? → A: The prototype passes it through with no
  check. The spec adds a warning, the same as a mistyped icon in spec 005.

## Assumptions

- The prototype branch is the reference for the look. Its code and styles are ported onto main's
  current stylesheet split, never redrawn.
- samueljennings.dev at `92046eb` is a fair picture of the prototype: it uses every directive,
  option and the metadata key, and was built from that commit.
- Out of scope: reading `secondary_sidebar_items` as a dictionary of page patterns (#43), and
  ABlog's pages (#79).
