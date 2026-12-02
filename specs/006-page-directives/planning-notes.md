# Planning notes

Notes for whoever builds this feature. Each is answered by name in the research.

**The prototype.** Branch `prototype-timeline`, nine commits from `6035766` to `92046eb`. It has no
`PROTOTYPE.md`; the commits and samueljennings.dev (which pins this package at `92046eb`) are the
record. This feature is that branch without the `wordmark` directive (commit `acc7915` and the wordmark parts of later commits), which Sam ruled out because it is not a daisyUI component. Port its code and styles onto main, which has
since split the stylesheet (#73) and released v0.2.0. Never redraw them.

**The real-world check.** samueljennings.dev (`~/projects/samueljennings/samueljennings.dev`, dev
server on port 8064) uses every directive, option and the metadata key. Build it against this
branch with no source changes and compare its home, career and education pages with the build on
`92046eb`.

**The site's two wordmarks.** `site/projects/fair-dm.md:17` and `site/projects/django-mvp.md:17`
use `{wordmark}`. Against this branch those two pages fail to build until the site draws its logos
itself. For the real-world check, build the site with those two directives replaced locally; the
replacement itself lands on the site's repository with the move to the release.
