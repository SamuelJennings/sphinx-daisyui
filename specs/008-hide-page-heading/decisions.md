# Decisions

## A page setting, not a directive

Sam, 2026-12-02. The prototype's `wordmark` directive is replaced by the file-wide metadata
`html_theme.hide_page_heading` ("hides the h1 heading on a page. Then a user can add their own
image using any other directive"). It covers a logo and anything else a page wants at its head, and
adds no directive.

**ADR:** none — Article XIII already decides that the theme adds directives only for daisyUI's
own components.

## Light and dark versions through classes

Self-resolved. Without the directive's `:dark:` option, a logo needs another way to swap with the
mode. pydata-sphinx-theme's `only-light` and `only-dark` classes do that on any image or block, and
Article X takes its names where it has them.

**ADR:** none — Article X already decides the names.

## D1 The flag is read with the theme options' own reader

Design review (ARCH-001). `ThemeOptions.flag` already reads `true`, `1`, `yes`, `on` and a real
boolean, and is tested; the page metadata is read through it rather than a new `is_true`.

**ADR:** none — local to this feature, it reuses an existing reader.

## D2 No stylesheet tests

Design review (ARCH-002). The rules are styling, which the testing standard leaves to the eye
(§1); the side-by-side check against samueljennings.dev and the browser pass look at them. The
tests cover the page flag, the class on the article and the heading kept in the page.

**ADR:** none — the testing standard already decides it.

## D3 A page-level class on the article, not a rule keyed to what follows the heading

The prototype hid the heading when a `.daisy-wordmark` block followed it. With no block, the page
says it, and `daisy-hide-page-heading` on `<article class="daisy-sphinx-content">` keys both the
hidden heading and the introduction rule.

**ADR:** none — follows from Sam's choice of a page setting, recorded above; nothing else inherits it.

## D4 The hidden heading's `#` link is not displayed

A visually hidden heading's link would take keyboard focus with nothing drawn (Article XIV,
WCAG 2.4.7). It is `display: none`; the heading's id stays, so links to the page top still land.

**ADR:** none — local to this feature.

## D5 The light and dark classes live with the frame

`only-light` and `only-dark` widen the navbar logo's mode rules in `frame.css`, so they follow the
mode exactly as the logo does. The stand-alone body stylesheet, used without the theme, has no mode
attributes to follow and does not get them; the reference says so.

**ADR:** none — local; it extends an existing rule.

## D6 The README is not changed

Nothing in the README describes page headings or images, so nothing there goes stale. The
reference and the changelog carry the feature.

**ADR:** none — documentation scope only.

## D7 Built in this session, not dispatched

Five small tasks touching one function, one template line and a few CSS rules; a dispatch's brief
would be longer than the change.

**ADR:** none — a run decision.

## D8 A resized image's link is a block in the body flow

Found in the browser while writing the kitchen-sink page. Sphinx wraps an image given a width,
height or scale in a link to its full size (`a.image-reference`). The link is inline and the
body's flow rule does not list it, so the paragraph after it lost its gap, on any page, and
samueljennings.dev's logos carry `:height:`. The link is drawn as a block of the image's width
and joins the flow rule; it is centred when its image is centred or it sits in a centred figure,
and left inline around an image floated left or right. The media page's images stay where they
were on main. Telling authors to add Sphinx's `no-scaled-link` class instead was considered and
not taken: it puts the fault's cost on every author who resizes an image.

**ADR:** none — a fix to the body's existing flow rule, local to it.

## D9 The mode rules win over any display

With the link drawn as a block, the body's rule outranked the mode rule and the light logo's link
stayed visible in dark mode. The mode rules carry `!important`, as pydata-sphinx-theme's do: a
version for the other mode is never shown, whatever display the page gives it.

**ADR:** none — local to the mode rules.
