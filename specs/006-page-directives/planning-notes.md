# Planning notes

Notes for whoever builds this feature. Each is answered by name in the research.

**The prototype.** Branch `prototype-timeline`, nine commits from `6035766` to `92046eb`, with no
`PROTOTYPE.md`. Only its timeline is in this feature: `src/sphinx_daisyui/timeline.py`, the
timeline registration in `__init__.py`, the timeline block of `assets/content.css` and the
`badge-accent badge-sm align-middle` classes it added to `theme.css`. Port them onto main (which
has split the stylesheet since, #73), never redraw them. The avatar, the wordmark and the layout
changes on that branch are not this feature.

**The real-world check.** samueljennings.dev (`~/projects/samueljennings/samueljennings.dev`, dev
server on port 8064) uses the timeline on `career.md` and `education.md`, with `:compact:`,
`:name:` and `:badge:`. Build it against this branch and compare those pages with the build on
`92046eb`. Its other pages use the avatar, the wordmark and the secondary-sidebar metadata, which
this branch does not have: replace them locally for the check.

**Growing the catalogue.** Shape the code so that adding a component is one small module and one
registration, and the shared rules (escaping, warnings, the escape class) are not repeated per
component.
