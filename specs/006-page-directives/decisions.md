# Decisions

## Article XIII is amended rather than the directives shipped as a separate extension

Sam, 2026-12-02. The theme registers `timeline`, `timeline-item`, `avatar` and `wordmark` itself.
The amended article allows a directive that draws a daisyUI component for which Sphinx and the
supported extensions write no markup. The rule it keeps is the one that matters: the page-body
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
