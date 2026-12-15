# ABlog

Posts written with [ABlog](https://ablog.readthedocs.io/), so the pages it writes can be checked
against the theme: the <a href="archive/tag.html">tags</a>, <a href="archive/category.html">categories</a>, <a href="archive/author.html">authors</a>
and the <a href="archive/archive.html">whole archive</a>, and the previous and next links at the foot of each post.

## The category above a post's title

A post shows its first category above its title, as a link to the category's page, in the same
place and style as a page's [eyebrow](../../reference/page.md#the-eyebrow). A post's own
`eyebrow` in its front matter wins over its category, and `eyebrow: false` turns it off on that
post. A post with no category follows the [`page_eyebrow`](../../reference/options.md#page-eyebrow)
theme option, like any other page. The pages ABlog writes (the archive and the tag, category and
author pages) show no eyebrow.

To turn the category off on every post, set this in `conf.py`. Posts then follow `page_eyebrow`
like any other page:

```python
daisyui_ablog_eyebrow = False
```

## Latest posts

```{postlist}
:format: "{title}"
:date: "%-d %B %Y"
:excerpts:
```

```{toctree}
:hidden:
:glob:
:reversed:

posts/*
```
