# Decisions

## A page setting, not a directive

Sam, 2026-12-02. The prototype's `wordmark` directive is replaced by the file-wide metadata
`html_theme.hide_page_heading` ("hides the h1 heading on a page. Then a user can add their own
image using any other directive"). It covers a logo and anything else a page wants at its head, and
adds no directive.

## Light and dark versions through classes

Self-resolved. Without the directive's `:dark:` option, a logo needs another way to swap with the
mode. pydata-sphinx-theme's `only-light` and `only-dark` classes do that on any image or block, and
Article X takes its names where it has them.
