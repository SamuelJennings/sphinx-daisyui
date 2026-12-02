# Feature Specification: daisyUI components in a page

**Feature Branch**: `006-page-directives`

**Created**: 2026-12-02

**Status**: Draft

**Input**: Issue #78. The timeline is ported from the accepted prototype on the
`prototype-timeline` branch (up to `92046eb`), which samueljennings.dev runs on today.

**Goals**: none recorded yet. The repository has no `GOALS.md`, so this specification cites no
goal id.

**Depends on**: nothing open. It builds on the page-body styles (spec 003), delivered.

## Summary

A site author writes a daisyUI component straight into a page with a directive or a role named
after it, and the theme draws it with daisyUI's own classes, so it follows every daisyUI theme in
light and dark. The theme supports the components sites commonly ask for. It starts with three
and grows one component at a time.

**This specification is written to grow.** The components the theme supports are listed in the
component catalogue below. Each has its own section of acceptance scenarios, and every rule under
"Every component" applies to all of them. Adding a component later is a change to this
specification, made in the pull request that builds it: one row in the catalogue and one section
of scenarios. It needs no new specification.

Article XIII is amended in this feature: the theme may register a directive or role when it draws
one of daisyUI's own components that Sphinx and the supported extensions write no markup for, or
when the package's maintainers approve it. The article names no directive, so adding one never
changes it.

## Component catalogue

| daisyUI component | Written as | Options | Added |
|---|---|---|---|
| [Timeline](https://daisyui.com/components/timeline/) | `timeline` directive holding `timeline-item` directives | timeline: `:compact:`; item: title (argument), `:date:`, `:place:`, `:badge:`, `:name:` | this feature (#78) |
| [List](https://daisyui.com/components/list/) | `list` directive holding `list-row` directives | row: its content | this feature (#78) |
| [Badge](https://daisyui.com/components/badge/) | `badge` role | its text | this feature (#78) |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A site author writes a daisyUI component in a page (Priority: P1)

A site author who wants a timeline, a list of rows or a badge in a page writes the directive or
role the catalogue names, with the options it lists, in reStructuredText or MyST. The page shows
the daisyUI component, in the site's daisyUI theme, and the theme's reference shows each one with
an example to copy.

**Why this priority**: it is the feature. A downstream site (samueljennings.dev) needs the timeline
now for its career and education pages.

**Independent Test**: build a test site that uses every component in the catalogue with every
option set and unset, in reStructuredText and MyST, and check the built markup, the links and the
warnings. Compare samueljennings.dev's career and education pages built on this branch with the
same pages built on `92046eb`.

#### Every component

1. **Given** any component in the catalogue, **When** the site builds, **Then** it is drawn with
   daisyUI's class names for that component.
2. **Given** any text or option value a site author writes into a component, holding markup
   characters, **When** the site builds, **Then** it reaches the page escaped.
3. **Given** any component, **When** a reader views it in any daisyUI theme, light or dark,
   **Then** every colour comes from that theme.
4. **Given** any component, **When** a screen reader or keyboard reader reaches it, **Then** it
   is announced as what it is (a list as a list), decoration is hidden from it, and anything it
   links to can be reached and shows its focus.
5. **Given** any component written inside an element with the escape class, **When** the site
   builds, **Then** it is drawn the same way.
6. **Given** content a component does not accept (another directive inside a `timeline`, say),
   **When** the site builds, **Then** the build warns, naming the file and line.

#### Timeline

7. **Given** a `timeline` holding several `timeline-item` directives, **When** the site builds,
   **Then** the page carries the items as one list, in the order written, joined by a line with a
   marker for each item.
8. **Given** an item with a date, a place and a badge, **When** the site builds, **Then** its
   date, title, place and badge are drawn with it, the badge as a daisyUI badge, and any of them
   left out is simply absent.
9. **Given** an item whose content has paragraphs, a list and links, **When** the site builds,
   **Then** that content is drawn under the item's title, the list marked and the links
   recognisable as links.
10. **Given** an item with `:name:` and a `{ref}` to that name on another page, **When** the site
    builds, **Then** the link leads to that item.
11. **Given** a timeline without `:compact:`, **When** a reader views it on a wide screen,
    **Then** the items alternate sides of the line; on a narrow screen, or at any width with
    `:compact:`, they sit on one side.

#### List

12. **Given** a `list` holding several `list-row` directives, **When** the site builds, **Then**
    the page carries one daisyUI list with one row per directive, in the order written.
13. **Given** a row whose content has several parts (a title, a line of text, a badge, a link),
    **When** the site builds, **Then** they are laid out across the row as daisyUI lays out a list
    row's parts.

#### Badge

14. **Given** `` {badge}`New` `` in a sentence, **When** the site builds, **Then** the word is
    drawn as a daisyUI badge inline with the text around it.

---

### Edge Cases

- A `timeline` or `list` with nothing in it draws nothing, and warns.
- A `timeline` with one item draws no line above or below it.
- Two `timeline-item` directives with the same `:name:` give Sphinx's own duplicate-label warning.
- A `badge` role with empty text draws nothing.

## Requirements *(mandatory)*

### Functional Requirements

**Every component**

- **FR-001**: The theme MUST register a directive or role for each component in the catalogue,
  named after the daisyUI component and its parts, with the options the catalogue lists.
- **FR-002**: Each component MUST be drawn with daisyUI's own class names for it, and every class
  it uses MUST be compiled into the shipped stylesheet (Article XII). Rules of the theme's own MAY
  only fit Sphinx's markup inside a component (spacing of nested content, list markers), never
  redraw the component.
- **FR-003**: Every value a site author writes into a component MUST reach the page escaped
  (Article V), and every colour MUST come from daisyUI tokens (Article XI).
- **FR-004**: Every component MUST meet Article XIV: announced as what it is, decoration hidden,
  links reachable with a visible focus.
- **FR-005**: Content a component does not accept MUST be left out with a build warning naming its
  location.
- **FR-006**: Each component MUST have a section in the theme's reference with an example in
  reStructuredText and MyST, and a page in the documentation's kitchen sink showing it, and be
  listed in `CHANGELOG.md` (Article VI).
- **FR-007**: Article XIII MUST be amended to allow a directive or role when it draws one of
  daisyUI's own components that Sphinx has no markup for, or when the package's maintainers approve
  it, without naming any directive, and `CONTEXT.md` MUST define
  **component directive** and the component catalogue. ("Component" alone already means a template
  placed in a component list.)

**Timeline**

- **FR-008**: The timeline MUST be drawn as daisyUI's vertical timeline, alternating on a wide
  screen and on one side on a narrow one or with `:compact:`, with each item's optional date,
  title, place, badge and body.
- **FR-009**: An item's `:name:` MUST work as a Sphinx label, so `{ref}` and `:ref:` reach it from
  any page.
- **FR-010**: The directive and option names MUST be those of the prototype, so samueljennings.dev's
  timelines build unchanged.

**List**

- **FR-011**: A `list` MUST be drawn as daisyUI's `list`, each `list-row` as a `list-row` holding
  its content's parts.

**Badge**

- **FR-012**: The `badge` role MUST draw its text as a daisyUI `badge`, inline.

### Key Entities

- **Component directive**: a directive or role that draws one daisyUI component in a page.
- **Component catalogue**: the table above; the list of daisyUI components the theme supports in a
  page.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: samueljennings.dev's career and education pages, built against this branch with no
  change to their sources, match the same pages built on `92046eb` side by side at 390, 1100 and
  1600 pixels wide in light and dark mode.
- **SC-002**: The test site using every catalogued component builds with warnings as errors.
- **SC-003**: No value written into a component reaches a built page unescaped.
- **SC-004**: Every catalogued component passes a keyboard and screen-reader walk.

## Clarifications

### Session 2026-12-02

- Q: The prototype adds directives, which Article XIII forbids. Amend it? → A: Yes (Sam). First
  only for daisyUI components ("happy building and supporting custom directives but ONLY if they
  directly relate to daisyui components"), then widened: the article allows daisyUI components
  "and any approved by package maintainers", so it never has to list directives one by one.
- Q: One feature per component, or one feature that grows? → A: One that grows (Sam): "Provide
  support for commonly requested daisyui components ... progressively add more and more as we go
  without creating new feature specs for each request." Each later component is a row in the
  catalogue and a section of scenarios, added by the pull request that builds it.
- Q: Which components in the first round? → A: Timeline, because samueljennings.dev needs it, and
  list and badge, as Sam suggested.
- Q: What about the prototype's avatar beside the title, the wordmark, dropping a page's secondary
  sidebar and centring the page? → A: None of them is a daisyUI component, so none is in this
  feature (Sam: a page heading avatar "is project specific, not a daisyui component"). A plain
  avatar component is not wanted either (Sam). The wordmark is approved by the maintainer as a
  feature of its own, #85. Dropping a page's secondary sidebar and centring the page are changes to
  the page frame, tracked as #84. The avatar beside the title is the site's own to draw.
- Q: Content in a `timeline` that is not an item: the prototype drops it silently. → A: It is still
  left out, and now warns, so the loss shows in the build log.

## Assumptions

- The prototype's timeline is the reference for its look; its code and styles are ported, not
  redrawn. List and badge have no prototype: their look is daisyUI's own.
- Out of scope: ABlog's pages (#79), which use daisyUI's list and badge classes directly in their
  templates and do not wait for this feature.
