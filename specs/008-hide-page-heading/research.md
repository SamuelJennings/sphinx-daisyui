# Research

## Assumptions checked

Run before the specification gate, 2026-12-02.

- **Page metadata reaches the theme.** `events.add_page_context` receives Sphinx's `context`,
  whose `meta` holds the file-wide metadata; the prototype read `html_theme.sidebar_secondary.remove`
  from there and samueljennings.dev's pages respond to it. (Main reads no page metadata yet; this
  feature is the first.)
- **The theme already swaps images by mode, but only for the navbar logo.** `assets/frame.css`
  shows `daisy-logo-light` / `daisy-logo-dark` by mode; no rule exists for `only-light` or
  `only-dark` in a page.
- **The site's use.** The FairDM page built on `92046eb` writes its `h1`, then a
  `daisy-wordmark` block with a light and a dark image, then its introduction paragraph.

## Research for the build

Run 2026-12-04, against main at `1789b3a` (FS-006 and FS-007 merged).

### The specification against what was delivered since

- **FS-006 (component directives).** It amended Article XIII to allow directives only for
  daisyUI's own components. This feature adds no directive (FR-006), so the two agree; a wordmark
  directive would now break the article as well as Sam's choice.
- **FS-007 (ABlog pages).** It draws ABlog's post pages through `page.html`. A post's heading is
  the page's `h1` like any other page's, so the metadata hides it there too. Nothing in either
  specification changes this one.

### Planning notes

- **The prototype (`acc7915`, `02f3821`).** Adopted in part. The rule that hides the heading
  (absolute, 1px, `clip-path: inset(50%)`, `white-space: nowrap`) is ported as the visually-hidden
  pattern, keyed to the page rather than to a `.daisy-wordmark` block. The introduction selector's
  `:is(h1, .daisy-wordmark) + p` is not ported: with no wordmark block, the paragraph follows the
  images, so the rule becomes "the first paragraph of the top section on a page whose heading is
  hidden". The `.daisy-wordmark img` rules are not ported, since the images are the body's own and
  the body already sizes them (`content.css`, "Pictures and maths").
- **The real-world check.** Adopted as written: samueljennings.dev's FairDM and django-mvp pages,
  rewritten locally, against their build on `92046eb`, at 390 and 1440 px in light and dark.

### Settled for the plan

- **What the metadata looks like when it arrives.** A scratch build showed `context["meta"]` holds
  `{'html_theme.hide_page_heading': 'true'}` for reStructuredText's `:html_theme.hide_page_heading:
  true` and `'True'` for MyST front matter's `yes`, because YAML reads `yes` as a boolean and MyST
  writes it back as a string. The value is read as text: `true`, `yes`, `1` and `on` in any case
  are true, anything else is false. The index pages' `meta` is `None`.
- **What the body looks like.** Sphinx writes `<section><h1>…</h1><img class="only-light">
  <img class="only-dark"><p>…</p></section>` for both parsers. An image at a section's top level is
  an `<img>` with no wrapper, so the first `p` among the section's children is the introduction.
- **Where the mode is.** `html[data-mode]` holds the mode the reader sees, and the system setting
  stands in until the script sets it (`assets/frame.css`, the navbar logo rules). The two classes
  follow the same four rules.
- **The `#` link in the heading.** Sphinx puts a focusable `a.headerlink` in every heading. In a
  visually hidden heading it would take focus with nothing drawn (WCAG 2.4.7), so it is taken out
  of the page's tab order by not displaying it. The heading's id stays, so a link to the page's
  top still lands.
- **Margins between the two images.** The body's flow rule gives the second of two adjacent
  blocks a top margin, even when the first is hidden. Without a rule, dark mode would draw the
  logo one flow-gap lower than light mode. A light/dark pair adjacent to each other gets no margin
  between them.

## What already exists

- **Reading page metadata**: Sphinx, `context["meta"]` in `html-page-context`.
- **Passing a page flag to the templates**: this repo, `events.add_page_context` and the `daisy`
  context.
- **Hiding something visually but not from screen readers**: the browser (the standard
  visually-hidden pattern), as Tailwind's `sr-only` writes it.
- **Showing a block in one mode only**: this repo, `assets/frame.css`'s logo rules, widened to the
  two new classes.
- **The introduction paragraph's style**: this repo, `assets/content.css`'s `h1 + p` rule, given
  a second selector.
- **New code**: one function reading a true value from text (`events.py`), and one class on the
  page's article (`layout.html`).
