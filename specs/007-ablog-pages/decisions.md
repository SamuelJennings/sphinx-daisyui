# Decisions

## D1 Templates only, no styles

Sam, 2026-12-02: "a couple of template overrides that utilize daisyui standard classes that are
already included with daisyui. I don't want to start writing lots of custom css in order to
support this. semantic daisyui class names in template overrides is the goal." The theme overrides
ABlog's templates with markup using daisyUI's component classes (`list`, `list-row`, `badge` and
the like), Tailwind utilities only where no component fits, and no stylesheet rules. The look
follows daisyUI's components; it is not a pixel copy of the site's CSS. The `postlist` directive is written as document
markup, not through a template, so it is out of scope and keeps the page-body styles' list.

**ADR:** none — the rule for this feature's templates; the constitution already holds the general one.

## D2 Generic templates, not the site's

Self-resolved. The site's templates hard-code "All articles by date", "Nothing here yet" and a
footer linking `articles/index` and its archive pages. A theme cannot know any of those
addresses, so its templates use ABlog's own titles and headers, put fixed text in the message
catalogue, and leave the site's footer out (D9 adds generic links in its place). The site keeps
any wording it wants with a template of its own, which FR-001 lets it do.

**ADR:** none — local to this feature's templates.

## D3 The post information is in scope; ABlog's other sidebar templates are not

Self-resolved from the request, which named the post information and not the others. The tag
cloud, recent posts and archive sidebars still render through the page-body styles and can be
taken up as one more story later.

**ADR:** none — a scope call for this feature.

## D4 ABlog's precedence switch is the one option in theme.toml a site does not set

ABlog only lets a theme's templates win when the theme's configuration answers
`ablog_inject_templates_after_theme`. The theme declares it in `theme.toml [options]`, which makes
it a key `html_theme_options` accepts and then ignores. Article X rules that out for another theme's
configuration; this is an extension's hook with no other way in, so it is recorded here as the one
exception, and the reference says setting it has no effect.

**ADR:** docs/adr/0005-let-ablog-put-its-templates-after-the-themes.md

## D5 Built directly, reviewed independently

The stories are template work of a few files each, so they are built directly, test first. The
design and code reviews are each done by a separate reviewer, so they stay independent of the
build.

**ADR:** none — local to this run.

## D6 The escape class sits on the component markup only

Design review: wrapping each template whole would take its headings out of the page-body styles.
The escape class goes on the jump-link navigation, the row lists and the previous and next links;
headings stay in the page body.

**ADR:** none — local to this feature's templates.

## D7 The post information leaves out ABlog's Disqus comment count

ABlog's `postcard2.html` ends with a comment-count link that loads Disqus' counting script. The
spec lists the date, update, authors, locations, languages, categories and tags, and the
comment thread itself stays on the post (`page.html`), so the count is left out: a second
third-party script in the sidebar for a number the thread already shows. A site that wants it
overrides `ablog/postcard2.html`.

**ADR:** none — local to this feature's templates.

## D8 One shared macro file for the rows

`catalog.html` and `collection.html` draw the same rows, so the row markup and the post link
live once, in `ablog/rows.html`, imported by both. ABlog ships no template of that name.

**ADR:** none — local to this feature's templates.

## D9 Rows carry their categories, and a collection ends with browse links

The site comparison (SC-001) found two things the site draws that the plan left out: each row's
categories as small links under its title, and links at the foot of a collection to every post
and to the tag and category indexes. FR-012 needs both for the site to drop its templates, so
the theme draws them from ABlog's own data (`post.category`, `ablog.posts`, `ablog.tags`,
`ablog.category`), never from a site's paths. The site's "All articles" link leads to its own
hand-written articles page; the theme's leads to ABlog's page of every post.

**ADR:** none — local to this feature's templates.

## D10 A row wraps its date with daisyUI's `list-col-wrap`

daisyUI pins every child of a `list-row` to the grid's first row, so switching the grid's flow
does not stack it. The date takes `max-sm:list-col-wrap`, daisyUI's own class for a part that
moves to the next line, so a row stacks on a narrow screen without a rule of the theme's.

**ADR:** none — local to this feature's templates.
