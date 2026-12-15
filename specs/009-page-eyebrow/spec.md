# Feature Specification: Show what a page belongs to above its title

**Feature Branch**: `009-page-eyebrow`

**Created**: 2026-12-15

**Status**: Draft

**Input**: Issue #103. The design is agreed on the `prototype-page-eyebrow` branch (`PROTOTYPE.md`
there), shown in #102.

**Goals**: none recorded yet. The repository has no `GOALS.md`, so this specification cites no
goal id.

**Depends on**: nothing open. It works with the hidden page heading (FS-008), which is on `main`.

## Summary

A site author can show what a page belongs to on a short line above its title, the eyebrow: the
section of the site the page sits in, or a line the author writes for that page. It labels the page
without competing with its title.

There are two levels. For every page, the theme option `page_eyebrow = "section"` names the
top-level entry of the site navigation the page sits under, as a link to it. For one page, `eyebrow`
in the page's front matter sets its own text, which wins over the option and is plain text, or
`eyebrow: false` turns it off on that page. The default is no eyebrow anywhere, so a site that sets
nothing is unchanged.

The eyebrow and the title are written as one heading group, `<hgroup>`, the HTML standard's element
for a heading with a line that goes with it, so assistive technology reads the line as part of the
heading. A site recolours it with the custom property `--daisy-sphinx-eyebrow`.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A site author labels each page with what it belongs to (Priority: P1)

A site author sets `page_eyebrow = "section"` in `html_theme_options`, and every page deeper than
the top level shows the section of the site it belongs to above its title. On a page where the
section is not the right label, the author writes their own line in the page's front matter, or
turns the line off. If the site's colours call for it, the author recolours the line from the
site's own stylesheet.

**Why this priority**: it is the feature.

**Independent Test**: build a test site with a front page, top-level pages, pages one and two
levels below them, a page in no toctree, a Markdown and a reStructuredText page that set their own
text, a page that turns it off and a page with a hidden heading; build it with the option unset,
set to `"section"`, and set to an unknown word, and check each page's markup and the build's
warnings.

**Acceptance Scenarios**:

1. **Given** a site that does not set `page_eyebrow`, or sets it to `""`, `False` or `"false"`,
   **When** it builds, **Then** no page has an eyebrow and every page title is written as before.
2. **Given** `page_eyebrow = "section"`, **When** the site builds, **Then** each page below the top
   level has an eyebrow naming the top-level entry of the site navigation it sits under, linked to
   that entry's page, however deep the page sits.
3. **Given** `page_eyebrow = "section"`, **When** the site builds, **Then** the front page, the
   top-level pages and any page in no toctree have no eyebrow.
4. **Given** a Markdown page whose YAML front matter sets `eyebrow` to some text, or a
   reStructuredText page whose field list at the top sets `:eyebrow:`, **When** the site builds,
   **Then** that page's eyebrow is that text, whatever `page_eyebrow` says, shown as written with no
   link and no markup interpreted.
5. **Given** a page whose front matter sets `eyebrow: false`, or sets it empty, **When** the site
   builds with `page_eyebrow = "section"`, **Then** that page has no eyebrow and the others keep
   theirs.
6. **Given** `page_eyebrow` set to a value the theme does not know, **When** the site builds,
   **Then** the build warns once, naming the option and the values it takes, and no page has an
   eyebrow from the option.
7. **Given** a site stylesheet that sets `--daisy-sphinx-eyebrow`, **When** a reader views a page
   with an eyebrow, **Then** the eyebrow is drawn in that colour, and without it the eyebrow is
   drawn in a colour taken from the daisyUI theme's tokens, in every daisyUI theme and mode.
8. **Given** a page with an eyebrow whose heading is hidden with `html_theme.hide_page_heading`,
   **When** a reader views it, **Then** the eyebrow is hidden with the title, and stays in the page
   for screen readers.
9. **Given** the built documentation, **When** a site author reads the theme's reference, **Then**
   the option, the front-matter key in both Markdown and reStructuredText, the off switch, the
   eyebrow's class and the custom property are documented with examples, and the documentation's
   own pages show each case.

---

### User Story 2 - A reader sees where a page belongs and goes there (Priority: P2)

A reader arriving on a page from a search or a link sees what it belongs to above its title, and
follows the line to its section's page. A reader using a screen reader hears the line as part of
the page's heading, not as the first paragraph of the page.

**Why this priority**: it is what the author's setting is for. It is a story of its own because it
is the reader, not the author, who does it.

**Independent Test**: build the test site with `page_eyebrow = "section"`; on a page below the
top level, follow the eyebrow's link, reach it with the keyboard, and read the page's heading
structure.

**Acceptance Scenarios**:

1. **Given** a page with an eyebrow from the section, **When** the reader follows it, **Then** they
   reach the page of that section.
2. **Given** the same page, **When** the reader moves through it with the keyboard, **Then** the
   eyebrow's link can be reached, shows a visible focus state, and comes before the title's own
   heading link.
3. **Given** any page with an eyebrow, **When** assistive technology reads the page's structure,
   **Then** the eyebrow and the title form one heading group, and the page still has exactly one
   top-level heading, the title.
4. **Given** a page with an eyebrow, **When** the reader looks at the browser tab, the site
   navigation, the breadcrumbs, On this page, the previous and next links or the search dialog's
   results, **Then** the page is named by its title alone, as before.
5. **Given** a page with a hidden heading and an eyebrow, **When** the reader moves through it with
   the keyboard, **Then** no hidden link takes focus.
6. **Given** a page with an eyebrow, **When** the reader views it, **Then** the first paragraph
   after the title is still drawn as the page's introduction.

---

### Edge Cases

- Only the page's own title gets an eyebrow: the first top-level heading. Section headings, and a
  second top-level heading in a reStructuredText page that has more than one, get none.
- A page with no title has no eyebrow, whatever its front matter says.
- A page two or more levels below the top shows the top-level section, not its immediate parent.
- A page listed in toctrees of two sections shows the one section the theme's site navigation
  places it in.
- The section is named as the site navigation names it, so a toctree entry with an explicit title
  shows that title.
- Text from front matter is escaped: `<`, `&` and quotes in it show as written, never as markup.
- A reStructuredText page's `:eyebrow:` field is page metadata and is not drawn as a field list in
  the page.
- The eyebrow is not part of the page's text in Sphinx's search index, the On this page list or
  the page title.
- A site that shows page bodies outside the theme, from `sphinx-build -b json` with the page-body
  stylesheet on its own, gets the eyebrow in the body and drawn by that stylesheet, as the
  translator that writes it serves every HTML-format builder.
- On a page with a hidden heading, the eyebrow's text is still read by screen readers with the
  heading, but its link is not in the keyboard order.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001** (US1): The theme MUST have a theme option `page_eyebrow`, empty by default. `""`,
  `False` and `"false"` MUST draw no eyebrow from the option. Any other value than those and
  `"section"` MUST be reported by one build warning naming the option and its values, and MUST draw
  no eyebrow from the option (Article X: no option value is accepted and ignored).
- **FR-002** (US1): With `page_eyebrow = "section"`, each page that sits under a top-level entry of
  the site navigation, and is not that entry's page itself, MUST have an eyebrow naming that entry
  as the site navigation names it, linked to its page. The front page, top-level pages and pages in
  no toctree MUST have none.
- **FR-003** (US1): The section MUST be found without calling a private Sphinx function directly
  from the eyebrow code: through the theme's own navigation code, which already finds a page's
  top-level section, or a public Sphinx API.
- **FR-004** (US1): `eyebrow` in a page's file-wide metadata (YAML front matter on a Markdown page,
  the field list at the top of a reStructuredText page) MUST set that page's eyebrow and win over
  the option. Its text MUST be written as plain, escaped text with no link (Article V).
- **FR-005** (US1): `eyebrow: false` (the boolean, or the word in any case) or an empty value in a
  page's metadata MUST give that page no eyebrow, whatever the option says. Any other value is the
  eyebrow's text.
- **FR-006** (US1, US2): Only the page's own title, its first top-level heading, MUST get an
  eyebrow. The eyebrow MUST be written as a paragraph with the class `daisy-sphinx-eyebrow` before
  the title's `h1`, both inside one `hgroup`. A page with no eyebrow MUST have its title written as
  before this feature.
- **FR-007** (US1): The eyebrow's colour MUST be set by the custom property
  `--daisy-sphinx-eyebrow`, whose default is a muted colour built from daisyUI tokens (Article XI)
  that meets WCAG 2.2 AA contrast on daisyUI's default light and dark themes (Article XIV).
- **FR-008** (US2): The eyebrow's link MUST be reachable with the keyboard and show a visible focus
  state (Article XIV).
- **FR-009** (US1, US2): On a page whose heading is hidden with `html_theme.hide_page_heading`, the
  eyebrow MUST be hidden with the title and kept for screen readers, and its link MUST NOT take
  keyboard focus.
- **FR-010** (US2): The page-body rules that key on the page title MUST treat the heading group as
  the title: the first paragraph after it is drawn as the page's introduction, with and without a
  hidden heading, and the spacing after the title is unchanged.
- **FR-011** (US2): The page's name in the browser tab, the site navigation, the breadcrumbs, On
  this page, the previous and next links and the search index MUST NOT change.
- **FR-012** (US1): The option, the front-matter key in Markdown and reStructuredText, the off
  switch, the class and the custom property MUST be documented in the theme's reference with
  examples, and listed in `CHANGELOG.md` and the README's feature list (Article VI). The
  documentation site MUST set `page_eyebrow = "section"` and show text set in Markdown front
  matter, text set in a reStructuredText field, the section, and the off switch on its own pages.
- **FR-013** (US1): The eyebrow MUST NOT depend on ABlog or read any ABlog data. A post's category
  above its title is outside this feature.

### Key Entities

- **Eyebrow**: the short line above a page's title naming what the page belongs to. It has text,
  and, when it comes from the section, the page it links to.
- **Section**: the top-level entry of the site navigation a page sits under.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The documentation site built from the feature's branch matches the
  `prototype-page-eyebrow` branch side by side at 390 and 1440 pixels wide, light and dark, on
  `/kitchen-sink/typography.html`, `/kitchen-sink/code.html`, `/kitchen-sink/lists.html`,
  `/kitchen-sink/wide-page.html`, `/kitchen-sink/hidden-heading.html`, `/index.html` and
  `/reference/index.html`.
- **SC-002**: The eyebrow's default colour, measured against the page surface, has a contrast ratio
  of at least 4.5:1 in daisyUI's default light and dark themes.
- **SC-003**: A keyboard walk of the documentation's hidden-heading page and of a page with a
  linked eyebrow reaches every visible link once and nothing that is hidden.
- **SC-004**: With `page_eyebrow` unset, every page of the test site is written as it is on `main`
  where the page title is concerned.
- **SC-005**: The test site and the documentation build with warnings as errors.

## Clarifications

### Session 2026-12-15

- Q: Which front-matter values turn the eyebrow off on a page? → A: `false`, as a boolean or the
  word in any case, and an empty value. Every other value is text to show, so a series called "None"
  can still be named, and one called "No" can be named when it is quoted, since YAML reads an
  unquoted `No` as false. Integrated into FR-005.
- Q: What does a `page_eyebrow` value the theme does not know do? → A: The build warns once and
  draws no eyebrow from the option, as `default_mode` does for an unknown mode. `False` and
  `"false"` mean none, as the theme's other options read them. Integrated into FR-001.
- Q: Is the section named by its page's title or by its entry in the navigation? → A: By its entry
  in the navigation, so the line names it as the sidebar and the header links do. They differ only
  where a toctree gives an entry an explicit title. Integrated into FR-002.
- Q: Which section does a page listed in two sections' toctrees show? → A: The one the theme's site
  navigation places it in, so the eyebrow and the sidebar agree. Edge case.
- Q: On a page with a hidden heading, can the eyebrow's link take keyboard focus? → A: No. The
  hidden heading's own link is already taken out of the keyboard order so nothing invisible takes
  focus; the eyebrow's link follows the same rule. Integrated into FR-009.

## Rules this changes

None. The README's *Scope & philosophy*, and every article of `CONSTITUTION.md`, were read against
the stories:

- The eyebrow is set by a theme option and page metadata, not a directive or role, so the README's
  "A library of directives" line and Article XIII are untouched.
- `page_eyebrow` is the theme's own option; pydata-sphinx-theme has no option for it (Article X).
- The theme writes no fixed text into the eyebrow; its text comes from the site's own pages and
  navigation, which Article VIII leaves untranslated.
- Article V (escaping), Article IX (cohesion), Article XI (tokens) and Article XIV (contrast and
  focus) apply to the build as written, and the requirements above follow them.

## Assumptions

- Out of scope, and named here so the build does not reach for it: a post's ABlog category above
  its title and its `conf.py` switch, which follow this feature as a change to the ABlog pages'
  specification (FS-007, #104); the eyebrow on ABlog post cards and listings; a link on text set in
  front matter; any page or screen that neither `main` nor the prototype has.
- The front-matter key is `eyebrow`, as Sam agreed on the prototype, not a name under the
  `html_theme.` prefix.
