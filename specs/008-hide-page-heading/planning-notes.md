# Planning notes

**The prototype.** Branch `prototype-timeline`, commit `acc7915` and the wordmark parts of
`02f3821`, for how the hidden heading and the introduction rule were done there (the hidden-title
rule and `section:has(> .daisy-wordmark) > h1` in `assets/content.css`). Port what still applies.

**The real-world check.** samueljennings.dev's `site/projects/fair-dm.md` and
`site/projects/django-mvp.md` use `{wordmark}` with a dark version. Rewrite them locally to the
metadata and two `image` directives and compare with the build on `92046eb` (dev server 8064).
