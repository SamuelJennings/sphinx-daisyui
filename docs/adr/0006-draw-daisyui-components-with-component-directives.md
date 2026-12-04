# ADR 0006 — Draw daisyUI's components with component directives

**Status:** accepted

## Decision

The theme registers a directive or role for a daisyUI component that Sphinx and the extensions
it supports write no markup for, or for one the package's maintainers approve. Article XIII says
so without naming any. The components the theme draws are listed in the component catalogue in
the page-body reference.

The directives live in `sphinx_daisyui.directives`, one module per component, each with a
`register` function listed in one tuple. A shared `base` module holds what they all do:

- a container directive keeps only its own parts and warns, naming the file and line, for
  anything else, for an empty container and for a part written outside one;
- every component's outer element carries the escape class, so the page-body styles leave
  daisyUI's look alone;
- text is escaped with `markupsafe.escape` and attributes through the translator.

The directives are registered when a site selects the theme, and have HTML visitors only. A
timeline item's node is added to the standard domain's enumerable nodes when the builder
starts, so its `:name:` is a label `{ref}` can reach by the item's title however the theme is
selected. A part left out because it is outside its container takes its label with it.

## Why

Sites ask for daisyUI components that have no Sphinx markup, such as a timeline. Raw HTML inside
the escape class can draw them, but it is not escaped, does not take Sphinx content, and gives
no label to link to. One directive per component, with the shared rules in one place, lets the
catalogue grow one small module at a time without the article or the rules changing.

## Revisit if

Sphinx or a supported extension starts writing markup for a catalogued component, or a
component directive needs a builder other than HTML.
