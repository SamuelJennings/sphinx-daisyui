# Component directives

daisyUI components drawn with the theme's directives and role. The
[reference](../reference/page-body.md#component-directives) has the source of each.

## Timeline

```{timeline}

:::{timeline-item} Version 1.0
:name: kitchen-sink-timeline-release
:date: 2026
:place: Released on PyPI
:badge: Latest

The first stable release, with:

- the component directives;
- [ABlog](https://ablog.readthedocs.io) support.
:::

:::{timeline-item} Version 0.2
:date: 2025
:place: Released on PyPI

The page-body styles ship on their own, for a site that already loads daisyUI.
:::

:::{timeline-item} Version 0.1
:date: 2024

The first release.
:::
```

### Compact

```{timeline}
:compact:

:::{timeline-item} Planned
:date: Next

One side of the line at every width.
:::

:::{timeline-item} Done
:date: Earlier

{ref}`A link back to the first timeline's latest item <kitchen-sink-timeline-release>`, and
one that shows its title: {ref}`kitchen-sink-timeline-release`.
:::
```

## List

```{list}
:::{list-row}
**sphinx-daisyui**

A Sphinx theme drawn with daisyUI 5.

{badge}`New`
:::

:::{list-row}
**daisyUI**

Component classes for Tailwind CSS, with a theme for every taste.

[daisyui.com](https://daisyui.com)
:::

:::{list-row}
**Sphinx**

The documentation generator.
:::
```

### Inside a timeline item

`````{timeline}
:compact:

::::{timeline-item} A release with a list of what changed
```{list}
:::{list-row}
**Added**

The component directives.
:::

:::{list-row}
**Fixed**

The JSON build.
:::
```
::::
`````

## Badge

A sentence with a {badge}`badge` inside it, and one more: {badge}`Beta`.
