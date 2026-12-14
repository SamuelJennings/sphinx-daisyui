project = "Blog"
copyright = "2026, Test"
extensions = ["ablog"]
html_theme = "daisyui"
html_sidebars = {"**": ["sidebar-nav.html", "ablog/postcard.html"]}
blog_path = "blog"
blog_post_pattern = "posts/*"
blog_title = 'Notes <b>&"'
blog_baseurl = "https://example.org/"
blog_authors = {
    "ann": ('Ann <b>&"', "https://example.org/ann"),
    "bob": ("Bob", None),
    "cy": ("Cy, who writes nothing", None),
}
blog_locations = {"berlin": ("Berlin", None)}
blog_languages = {"de": ("German", None)}
