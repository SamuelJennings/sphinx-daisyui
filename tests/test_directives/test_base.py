"""The rules every component directive keeps, through a site that uses them all."""

import pytest
from sphinx.testing.util import SphinxTestApp


@pytest.mark.sphinx("html", testroot="directives", freshenv=True)
class TestSite:
    def test_a_site_using_every_component_builds_without_a_warning(
        self, app: SphinxTestApp
    ) -> None:
        app.build()
        assert app.warning.getvalue() == ""
