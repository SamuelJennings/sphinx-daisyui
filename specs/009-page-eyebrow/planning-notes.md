# Planning notes

**The prototype.** Branch `prototype-page-eyebrow` (commits `430121a`, `9a0bd52`, `2a0eede`), its
`PROTOTYPE.md`, and #102. This feature is stories 1 to 4 of `PROTOTYPE.md` ("The feature"). The
ABlog category eyebrow and `daisyui_ablog_eyebrow` are not part of it (#104).

**The look is carried across, never redrawn.** Port these files from the prototype, and name each
one in the plan with where it lands:

- `assets/content.css`: the eyebrow's type and colour, the title group's spacing, and the four
  selectors that read `section > h1` widened to `hgroup` (lead paragraph and hidden heading).
- `src/sphinx_daisyui/body.py`: `open_eyebrow`, `is_page_title`, and the `</hgroup>` in
  `depart_title`.
- `src/sphinx_daisyui/eyebrow.py`, without `from_category` and the ABlog source.
- `src/sphinx_daisyui/theme/daisyui/theme.toml`: `page_eyebrow = ""`.
- `docs/reference/page.md` ("The eyebrow") and `docs/reference/options.md` (`page_eyebrow`),
  without the ABlog link and the `category` value of `data-eyebrow-source`.
- `docs/conf.py`: `"page_eyebrow": "section"`.
- The kitchen-sink pages that show each case: `typography.rst` (reStructuredText field),
  `code.md` (Markdown front matter), `wide-page.md` (`eyebrow: false`), and `lists.md`, which
  shows the section with no change of its own.

**Questions the plan answers by name:**

(a) "section" must not call Sphinx's private `_get_toctree_ancestors` from the eyebrow code. Use
the theme's own navigation code or a public API. Note that `SiteNavigation.section_doc` in
`navigation.py` already answers "which top-level page holds this one", and itself calls the same
private function: reusing it keeps that call in one place; say whether a public route exists, and
whether `section_doc`'s check against the root's toctree gives the same pages as the prototype's.
The section is named as the navigation names it (an explicit toctree title wins), which
`env.titles` does not give.

(b) The prototype's `eyebrow.py` is module functions sharing one subject. Article IX asks for a
class. Design it as one.

(c) The eyebrow's muted colour must meet WCAG 2.2 AA in daisyUI's default light and dark themes
(Article XIV), measured, at the size it is drawn.

(d) A page with `hide_page_heading` (FS-008) hides the eyebrow with the title, as the prototype
does. The prototype leaves the eyebrow's link in the keyboard order inside the hidden heading
group; the hidden heading's own link is taken out with `display: none`, and the eyebrow's link
needs the same (FR-009).

(e) No line of the README's *Scope & philosophy* or `CONSTITUTION.md` changes. Confirmed at
specification; recheck against the plan.

(f) An unknown `page_eyebrow` value warns once, as `check_modes` does for `default_mode`
(FR-001). The prototype ignores it silently.

(g) Front matter turns the eyebrow off only with `false` or an empty value (FR-005). The
prototype also treated "no", "none" and "off" as off.
