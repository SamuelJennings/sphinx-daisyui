---
html_theme.hide_page_heading: true
---

# A hidden heading

```{image} /_static/logo-light.svg
:alt: sphinx-daisyui
:class: only-light
:width: 96px
```

```{image} /_static/logo-dark.svg
:alt: sphinx-daisyui
:class: only-dark
:width: 96px
```

This page hides its heading with `html_theme.hide_page_heading` and stands the theme's logo in
its place, in a light and a dark version. This paragraph is its introduction. The heading, "A
hidden heading", still names the page in the browser tab, the navigation and the breadcrumbs, and
a screen reader still announces it.

## A section under it

Sections under a hidden heading are drawn as on any other page.

```{image} /_static/logo-light.svg
:alt: Shown in light mode only
:class: only-light
:width: 48px
```

```{image} /_static/logo-dark.svg
:alt: Shown in dark mode only
:class: only-dark
:width: 48px
```

The classes `only-light` and `only-dark` work on any page, with or without a hidden heading.
Switch the mode to see the image above swap.
