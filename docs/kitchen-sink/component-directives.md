# Component directives

daisyUI components drawn with the theme's directives and role. The
[reference](../reference/page-body.md#component-directives) has the source of each.

## Timeline

```{timeline}

:::{timeline-item} Results published
:name: kitchen-sink-timeline-release
:date: Spring
:place: Journal article
:badge: Latest

The analysis written up, with:

- the data on a public repository;
- the code on [GitHub](https://github.com).
:::

:::{timeline-item} Fieldwork
:date: Winter
:place: Fifty-one sites

Measurements taken across the survey area over six weeks.
:::

:::{timeline-item} Survey planned
:date: Autumn

The sites chosen and the permits granted.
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
