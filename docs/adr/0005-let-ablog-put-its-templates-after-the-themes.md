# ADR 0005 — Let ABlog put its templates after the theme's

**Status:** accepted

## Decision

The theme sets `ablog_inject_templates_after_theme = "true"` in `theme.toml`, and ships its own
`page.html` and ABlog templates under `ablog/`. ABlog reads the setting from the theme's
configuration and puts its own templates after the theme's, so the theme's are used, and a
site's own templates still come first. The setting is the one entry in `theme.toml` that is
not an option of the theme's: setting it in `html_theme_options` has no effect, and the
reference says so.

## Why

ABlog adds its template folder ahead of the theme's unless the theme's configuration answers
that setting, and offers no other way for a theme to draw its pages. Declaring it is the only
way the theme's templates can win without a site writing templates of its own. Article X rules
out options that are accepted and ignored; this exception is narrower: an extension's hook,
read from the theme's own configuration, with no theme behaviour behind it.

Once ABlog's templates sit after the theme's, basic's `page.html` would shadow ABlog's, which
carries the feed link, the Font Awesome link, the previous and next links and the Disqus
thread. So the theme ships its own `page.html` carrying the same, and a site without ABlog gets
basic's body unchanged.

## Revisit if

ABlog changes how it orders its template folder or reads the setting, or Sphinx gives a theme a
way to place its templates ahead of an extension's.
