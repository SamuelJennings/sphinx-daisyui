# Planning notes

Notes for whoever builds this feature. Each is answered by name in the research.

**The look to port.** samueljennings.dev, branch `publish-articles`
(SamuelJennings/samueljennings.dev#2): `site/_templates/ablog/catalog.html` and
`collection.html`, and the look the "Article lists", "Chips" and `.ablog__prev-next` blocks of
`site/_static/site.css` give them. Sam, 2026-12-02: "this work only incorporates customization of
ABlog templates. I don't really want to be writing custom styles for this." Then, the same day: "semantic
daisyui class names in template overrides is the goal." So the site's look is the guide to what
each page shows, and daisyUI's component classes are how it is drawn (the templates folder is
already an `@source` of the stylesheet). Nothing is ported as CSS. Drop the site-specific wording and
links.

**The real-world check.** Build samueljennings.dev (`~/projects/samueljennings/samueljennings.dev`,
dev server on port 8064) against this branch with those templates and styles removed, and compare
with the `publish-articles` build.

**After release.** The site's own overrides come out in a separate pull request on that
repository.
