# Decisions

## D1 Two levels: a theme option and page front matter

Sam, 2026-12-15, on the prototype. Every page through `page_eyebrow` in `html_theme_options`, one
page through `eyebrow` in its front matter, which wins.

**ADR:** none. Article X already decides that the theme's options are its own.

## D2 ABlog is not part of this feature

Sam, 2026-12-15. ABlog is an add-on the theme styles, not part of the theme options. The category
eyebrow follows as a story added to the ABlog pages' specification (#104). Nothing here reads ABlog.

**ADR:** none — scope of this feature only.

## D3 Front-matter text has no link

Sam, 2026-12-15: "front matter text needs no link for now."

**ADR:** none — local to this feature, and a link can be added later.

## D4 Self-resolved choices

Each of these was left open by the issue and the prototype, and was decided while writing the
specification.

- **The off switch in front matter is `false` or empty, nothing else.** The prototype also read
  "no", "none" and "off" as off, which would stop a page from naming a series "None". `false` is
  the word Sam's design uses.
- **An unknown `page_eyebrow` value warns once and draws none.** Article X: no option value is
  accepted and ignored. `default_mode` already warns this way. `False` and `"false"` mean none, as
  the theme's flags read them.
- **The section is named as the site navigation names it.** The prototype used the section page's
  title. They differ only where a toctree gives the entry an explicit title, and then the eyebrow
  should match the sidebar and header links the reader sees beside it.
- **A page in two sections' toctrees shows the one the navigation places it in**, so the eyebrow
  and the sidebar agree.
- **On a hidden heading, the eyebrow's link takes no keyboard focus.** The prototype hides the
  eyebrow with the title but leaves its link focusable inside the
  clipped group. FS-008 already takes the heading's own link out so nothing invisible takes focus.
- **No rule of the README or constitution changes.** The eyebrow is page metadata and a theme
  option, not a directive; its text is the site's own, so nothing is translated.
- **The front-matter key stays `eyebrow`**, as agreed on the prototype, rather than moving under
  the `html_theme.` prefix FS-008 used for `hide_page_heading`.
- **The success criteria are measured on the documentation site this feature changes**:
  `docs/conf.py` sets `page_eyebrow = "section"` and the kitchen-sink pages are ported here.

**ADR:** none — each is local to this feature.

## D5 The hidden heading's eyebrow is written without its link

A style rule that hid the link would hide its text from screen readers too, so the translator
writes the section's name as plain text inside the heading group when the page hides its heading.
The text stays for assistive technology, and nothing invisible takes keyboard focus (FR-009).

**ADR:** none — local to this feature, nothing downstream inherits it.

## D6 The section comes from the navigation code

`SiteNavigation.section` pairs the existing section lookup with the header link of the current
entry, so the eyebrow names the section as the header and sidebar do and the private Sphinx call
stays in one place (FR-002, FR-003).

**ADR:** none — local to this feature, nothing downstream inherits it.

## D7 Front-matter off words are read as text

MyST gives `eyebrow: false` as the text `False` and an empty `eyebrow:` as `null`, so the reader takes `false` and `null` in any case, and an empty value, as off. A page cannot name a series "null". This narrows the spec's "any other value is the eyebrow's text" by one word.

**ADR:** none — local to this feature, nothing downstream inherits it.

## D8 Review notes carried into the build

The section is the first top-level entry marked current, none when the page is itself a top-level entry; the eyebrow's navigation is built at depth one; the translator decides whether to link; the link is written with `starttag`. `Eyebrow` and `Section` are added to `CONTEXT.md`.

**ADR:** none — local to this feature, nothing downstream inherits it.

## D9 The gap after a title with an eyebrow follows the spec, not the prototype's stylesheet

Two rules that key on a heading directly before a section or a light and dark image pair named only `h1`, so a title with an eyebrow got a 2.5rem gap before a subsection where a plain title gets 1rem. The prototype has the same omission. FR-010 says the spacing after the title is unchanged, so both rules name the heading group too.

**ADR:** none — local to this feature, nothing downstream inherits it.

## D10 An unquoted `No` in Markdown front matter is read by YAML as false

The parser turns the word into a boolean before the theme sees it, so the clarification that a series called "No" can be named holds for the quoted word, `eyebrow: "No"`. The reference says so.

**ADR:** none — local to this feature, nothing downstream inherits it.
