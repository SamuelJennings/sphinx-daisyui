# Decisions

## Article XIII is amended rather than the directives shipped as a separate extension

Sam, 2026-12-02. The theme registers `timeline`, `timeline-item` and `avatar` itself. The amended
article allows a directive only when it directly draws one of daisyUI's own components, for which
Sphinx and the supported extensions write no markup. Sam: "happy building and supporting custom
directives but ONLY if they directly relate to daisyui components". The rule it keeps is the one that matters: the page-body
styles never restyle what another extension writes. A separate opt-in extension was the
alternative; it would have cost every site one line in `extensions` and the theme a second entry
point for no gain.

## Two warnings the prototype does not give

Self-resolved. The prototype silently drops content in a `timeline` that is not an item, and
passes image paths through without checking them. Both fail quietly in a built site. The spec
warns in both cases, which matches how the theme already treats a mistyped icon name (spec 005).
A site building with `-W` sees the mistake instead of shipping it.

## Centring the page is a frame change, not a story

Self-resolved. Nobody sets out to centre the page: it changes every site's wide-screen look. It is
written into spec 001 in this pull request, so that spec reads as current.

## The wordmark is not ported

Sam, 2026-12-02. The prototype's `wordmark` directive draws a logo in place of the page title. It
is not a daisyUI component, so under the amended Article XIII it does not belong in the theme.
samueljennings.dev does use it, on `projects/fair-dm.md` and `projects/django-mvp.md`. Those two
pages move to markup of the site's own (the logo as an image in place of the title, the title kept
for the tab, the navigation and screen readers) in the pull request that moves the site to this
release. The theme does not carry a site-specific directive to spare that change. Its styles in the prototype's `content.css` (the hidden title,
`.daisy-wordmark`, and the wordmark case of the introduction rule) are left behind with it.
