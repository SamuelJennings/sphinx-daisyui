# Planning notes

Notes for whoever builds this feature. Each is answered by name in the research.

**The look to port.** samueljennings.dev, branch `publish-articles`
(SamuelJennings/samueljennings.dev#2): `site/_templates/ablog/catalog.html` and
`collection.html`, and the "Article lists", "Chips" and `.ablog__prev-next` blocks of
`site/_static/site.css`. Port them, never redraw them. Drop the site-specific wording and links,
and replace the hex fallbacks with tokens.

**The real-world check.** Build samueljennings.dev (`~/projects/samueljennings/samueljennings.dev`,
dev server on port 8064) against this branch with those templates and styles removed, and compare
with the `publish-articles` build. Its `postlist` rows take the date from each post's first
paragraph (`:format: "{title}"` with `:excerpts:`), drawn with a sphinx-design calendar icon the
site hides; the theme's rows have to work for that and for ABlog's default
`{date} - {title}` format.

**After release.** The site's own overrides come out in a separate pull request on that
repository.
