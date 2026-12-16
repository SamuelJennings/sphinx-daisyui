---
sidebar_link: false
---

# Deeper pages

Pages nested below others, to show how a contents list in a page is drawn: the first two
levels open, the rest behind a toggle, as the sidebar does it. Its front matter sets
`sidebar_link: false`, so the sidebar draws it as a group that opens and closes rather than as
a link.

```{toctree}
:maxdepth: 4

second/index
deepest/index
third
```
