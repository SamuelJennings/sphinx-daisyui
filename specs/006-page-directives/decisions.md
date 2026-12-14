# Decisions

## D1 One feature that grows, one component at a time

Sam, 2026-12-02: "Provide support for commonly requested daisyui components. We can start with
timeline now because it is being requested by a downstream project. We can progressively add more
and more as we go without creating new feature specs for each request." The specification carries
a component catalogue and a set of rules every component meets. A later component is one new way
inside this feature, so it is a resolve run that adds a catalogue row and a section of scenarios
to this `spec.md` in the pull request that builds it.

**ADR:** none — how this feature's specification is organised; nothing in the code inherits it.

## D2 Article XIII allows daisyUI components, and any the maintainers approve

Sam, 2026-12-02: first "happy building and supporting custom directives but ONLY if they directly
relate to daisyui components", then "the constitution just says daisyui components and any approved
by package maintainers. Then we don't have to keep modifying it to list custom directives in the
future." The amended article names no directive.

**ADR:** docs/adr/0006-draw-daisyui-components-with-component-directives.md

## D3 What the prototype carried that does not come over

Sam, 2026-12-02. Not daisyUI components, so not in this feature:

- the `wordmark` directive, replaced by a page setting that hides the heading (#85, FS-008);
- the avatar's `:beside-title:` placement (used on the site's home page). Sam: a page heading
  avatar "is project specific, not a daisyui component". A plain avatar component is not wanted
  either (Sam).

The site draws the avatar beside its title in its own sources when it moves to a release that has this feature. Dropping
a page's secondary sidebar and centring the page are page-frame changes, tracked as #84.

**ADR:** none — scope of this feature.

## D4 The first round is timeline, list and badge

Sam suggested list and badge alongside the timeline. FS-007's templates use daisyUI's `list`,
`list-row` and `badge` classes directly and do not depend on these directives.

**ADR:** none — scope of this feature.

## D5 Directive names follow daisyUI's parts

`timeline` / `timeline-item` from the prototype; `list` / `list-row` the same way, after daisyUI's
`list` and `list-row` classes; `badge` as a role because a badge sits inside a line of text.

**ADR:** none — naming local to these directives; the catalogue records it.

## D6 A warning the prototype does not give

Self-resolved. The prototype silently drops content in a `timeline` that is not an item. The spec
keeps dropping it and warns, for every component, so a site building with `-W` sees the mistake.

**ADR:** docs/adr/0006-draw-daisyui-components-with-component-directives.md

## D7 The package is `directives`, not `components`

Design review. `CONTEXT.md` keeps "component" for a template placed in a component list, and the
theme already has `components/` templates. The package, its tests and its pages are named after
"component directive".

**ADR:** docs/adr/0006-draw-daisyui-components-with-component-directives.md

## D8 A name is a full label however the theme is selected

Design review, verified by a build. When a site selects the theme with `html_theme` alone, the
standard domain copies the enumerable nodes before the theme's `setup` runs, so registering the
item node with `add_enumerable_node` leaves its `:name:` anonymous. A `builder-inited`
handler adds the node to the domain's own list instead; the code review found the handler
alone does the job, so the node is registered with plain `add_node`.

**ADR:** docs/adr/0006-draw-daisyui-components-with-component-directives.md

## D9 HTML only

Design review. No requirement asks for other builders, and they never load the theme, so the
nodes get HTML visitors only. The passthrough visitors first planned are dropped.

**ADR:** docs/adr/0006-draw-daisyui-components-with-component-directives.md

## D10 A part outside its container warns and is left out

Design review. The prototype crashes on a `timeline-item` outside a `timeline`, and a `list-row`
outside a `list` would write an `<li>` with no list. Both now warn with their location and draw
nothing, as FR-005 asks for content a component does not accept. Comments inside a container are
dropped without a warning, so a commented-out item does not fail a `-W` build.

**ADR:** docs/adr/0006-draw-daisyui-components-with-component-directives.md

## D11 The shared body rules stop at the escape class

Design review. The prototype's `.daisy-timeline-body` rules were unscoped and would restyle a
daisyUI list nested in an item. They become `@scope (.daisy-directive-body) to
(.daisy-sphinx-escape)`, which leaves the prototype's own look unchanged.

**ADR:** none — a stylesheet detail local to the component directives.

## D12 Escaping with `markupsafe.escape`

Design review. Article V names `markupsafe.escape` for Python that builds markup, so the ported
visitors use it for text in place of the prototype's `translator.encode`, and write the item id
through `starttag`.

**ADR:** none — Article V already requires it.

## D13 Built directly, reviewed independently

The stories are a few small modules ported or written against a reviewed plan, so they are built
directly, test first, as FS-007 was. The design and code reviews are each done by a separate
reviewer, so they stay independent of the build.

**ADR:** none — local to this run.

## D14 A list row keeps daisyUI's own column sizes

Found at the real-world check. The plan gave a row's first part `list-col-grow`. daisyUI then
makes that column the only flexible one, and on a 390-pixel screen the title shrank to one
letter per line. Without it, daisyUI sizes the first column to its content and gives the second
the rest, which suits a title followed by a description.

**ADR:** none — local to the list directive.
