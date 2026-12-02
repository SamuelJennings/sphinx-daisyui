# Decisions

## Templates only, no styles

Sam, 2026-12-02: "a couple of template overrides that utilize daisyui standard classes that are
already included with daisyui. I don't want to start writing lots of custom css in order to
support this. semantic daisyui class names in template overrides is the goal." The theme overrides
ABlog's templates with markup using daisyUI's component classes (`list`, `list-row`, `badge` and
the like), Tailwind utilities only where no component fits, and no stylesheet rules. The look
follows daisyUI's components; it is not a pixel copy of the site's CSS. The `postlist` directive is written as document
markup, not through a template, so it is out of scope and keeps the page-body styles' list.

## Generic templates, not the site's

Self-resolved. The site's templates hard-code "All articles by date", "Nothing here yet" and a
footer linking `articles/index` and its archive pages. A theme cannot know any of those
addresses, so its templates use ABlog's own titles and headers, put fixed text in the message
catalogue, and leave the footer out. The site keeps any wording it wants with a template of its
own, which FR-001 lets it do.

## The post information is in scope; ABlog's other sidebar templates are not

Self-resolved from the request, which named the post information and not the others. The tag
cloud, recent posts and archive sidebars still render through the page-body styles and can be
taken up as one more story later.
