# Decisions

## One feature that grows, one component at a time

Sam, 2026-12-02: "Provide support for commonly requested daisyui components. We can start with
timeline now because it is being requested by a downstream project. We can progressively add more
and more as we go without creating new feature specs for each request." The specification carries
a component catalogue and a set of rules every component meets. A later component is one new way
inside this feature, so it is a resolve run that adds a catalogue row and a section of scenarios
to this `spec.md` in the pull request that builds it.

## Article XIII allows daisyUI components, and any the maintainers approve

Sam, 2026-12-02: first "happy building and supporting custom directives but ONLY if they directly
relate to daisyui components", then "the constitution just says daisyui components and any approved
by package maintainers. Then we don't have to keep modifying it to list custom directives in the
future." The amended article names no directive.

## What the prototype carried that does not come over

Sam, 2026-12-02. Not daisyUI components, so not in this feature:

- the `wordmark` directive, which the maintainer approved as a feature of its own (#85, FS-008);
- the avatar's `:beside-title:` placement (used on the site's home page). Sam: a page heading
  avatar "is project specific, not a daisyui component". A plain avatar component is not wanted
  either (Sam).

The site draws the avatar beside its title in its own sources when it moves to a release that has this feature. Dropping
a page's secondary sidebar and centring the page are page-frame changes, tracked as #84.

## The first round is timeline, list and badge

Sam suggested list and badge alongside the timeline. FS-007's templates use daisyUI's `list`,
`list-row` and `badge` classes directly and do not depend on these directives.

## Directive names follow daisyUI's parts

`timeline` / `timeline-item` from the prototype; `list` / `list-row` the same way, after daisyUI's
`list` and `list-row` classes; `badge` as a role because a badge sits inside a line of text.

## A warning the prototype does not give

Self-resolved. The prototype silently drops content in a `timeline` that is not an item. The spec
keeps dropping it and warns, for every component, so a site building with `-W` sees the mistake.
