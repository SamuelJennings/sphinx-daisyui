# Feature Specification: A page without a visible heading

**Feature Branch**: `008-hide-page-heading`

**Created**: 2026-12-02

**Status**: Draft

**Input**: Issue #85. It replaces the prototype's `wordmark` directive (branch
`prototype-timeline`, commit `acc7915`), which drew a logo in place of the page title. Sam chose a
page setting instead: hide the heading, and let the site author put whatever they like in its place
with the directives they already have.

**Goals**: none recorded yet. The repository has no `GOALS.md`, so this specification cites no
goal id.

**Depends on**: nothing open.

## Summary

A site author hides a page's heading with the file-wide metadata `html_theme.hide_page_heading:
true`, and heads the page with anything else: a logo with Sphinx's `image` directive, a figure, a
sphinx-design card. The heading stays in the page for the browser tab, the site navigation and
screen readers, and the first paragraph under whatever replaces it still reads as the page's
introduction.

So that a logo can have a light and a dark version, an image or any other block given the class
`only-light` is shown only in light mode and one given `only-dark` only in dark mode, the names
pydata-sphinx-theme uses for the same thing (Article X).

The theme adds no directive for this.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A site author heads a page with something other than its title (Priority: P1)

A site author writing a product or project page sets `html_theme.hide_page_heading: true` in the
page's file-wide metadata and puts the product's logo at the top with the `image` directive, once
with `:class: only-light` and once with `:class: only-dark`. Readers see the logo where the heading
was, in the version for their mode, and the paragraph after it as the page's introduction. The
page is still named by its heading everywhere else.

**Why this priority**: it is the feature. samueljennings.dev needs it for its FairDM and django-mvp
pages.

**Independent Test**: build a test site with a page that hides its heading and has a light and dark
logo under it, a page that does not, and pages that set the metadata to false or leave it out;
check the built markup, the page titles, the navigation and the warnings. Rebuild
samueljennings.dev's two project pages this way and compare them with their build on `92046eb`.

**Acceptance Scenarios**:

1. **Given** a page with `html_theme.hide_page_heading: true` (or `yes`, or `1`), **When** a reader
   views it, **Then** its main heading is not visible, and every other page shows its own.
2. **Given** the same page, **When** a screen reader reads it, or the reader looks at the browser
   tab, the site navigation, the breadcrumbs or a link to the page, **Then** the page is named by
   its heading as before.
3. **Given** a page with a hidden heading followed by an image and a paragraph, **When** a reader
   views it, **Then** the paragraph is drawn as the page's introduction, as it is under a visible
   heading.
4. **Given** an image, or any block, with the class `only-light`, and another with `only-dark`,
   **When** a reader switches between light and dark mode, **Then** only the one for the current
   mode is shown, on any page, whether or not its heading is hidden.
5. **Given** the metadata set to `false`, or not set, **When** the site builds, **Then** the page
   is unchanged.
6. **Given** the built documentation, **When** a site author reads the theme's reference, **Then**
   the metadata key and the two classes are documented with an example of a logo in place of the
   heading.

---

### Edge Cases

- A page with no heading at all is unchanged by the metadata.
- A hidden heading's link anchor still works: a link to the page's top lands there.
- `only-light` and `only-dark` follow the mode the reader chose, including auto following the
  system setting.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: A page whose file-wide metadata sets `html_theme.hide_page_heading` to a true value
  MUST be drawn with its main heading hidden from view but present in the page for assistive
  technology (Article XIV).
- **FR-002**: The page's name in the browser tab, the navigation, the breadcrumbs and links MUST
  NOT change.
- **FR-003**: The first paragraph after a hidden heading and whatever follows it at the head of the
  page MUST be drawn as the page's introduction.
- **FR-004**: Any element with the class `only-light` MUST be shown only in light mode, and one
  with `only-dark` only in dark mode, following the reader's mode as the navbar logo does.
- **FR-005**: The metadata key and the two classes MUST be documented in the theme's reference with
  an example, and listed in `CHANGELOG.md` (Article VI).
- **FR-006**: The theme MUST NOT add a directive for this (the prototype's `wordmark` directive is
  not ported).

### Key Entities

- **Hidden page heading**: a page's main heading kept in the page and its navigation but not drawn.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: samueljennings.dev's FairDM and django-mvp pages, rewritten to hide their heading and
  show their logo with two `image` directives, match their build on `92046eb` side by side at 390
  and 1440 pixels wide in light and dark mode.
- **SC-002**: A screen-reader walk of a page with a hidden heading announces the heading.
- **SC-003**: The test site builds with warnings as errors.

## Clarifications

### Session 2026-12-02

- Q: Keep the prototype's `wordmark` directive, or something else? → A: Something else (Sam):
  "`html_theme.hide_page_heading` which hides the h1 heading on a page. Then a user can add their
  own image using any other directive." It needs no directive and suits any replacement, not only
  a logo.
- Q: How does a logo get a dark version without the directive's `:dark:` option? → A: The classes
  `only-light` and `only-dark`, pydata-sphinx-theme's names, on any image or block.
- Q: Does the metadata follow pydata-sphinx-theme's naming? → A: Its `html_theme.` prefix, as
  `html_theme.sidebar_secondary.remove` does. pydata-sphinx-theme has no key for hiding the
  heading, so the name is this theme's own.

## Assumptions

- samueljennings.dev changes its two project pages from `{wordmark}` to the metadata and two
  `image` directives when it moves to the release that has this feature.
- Out of scope: daisyUI components in a page (#78) and a page without the secondary sidebar (#84).
