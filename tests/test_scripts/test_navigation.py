import pytest
from sphinx.testing.util import SphinxTestApp

from .conftest import Open

pytestmark = pytest.mark.e2e

GROUPS = pytest.mark.sphinx("html", testroot="groups", freshenv=True)
GROUP = ".daisy-nav-group"


class TestGroups:
    @GROUPS
    def test_clicking_a_group_opens_it_and_clicking_again_closes_it(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html")
        group = page.locator(GROUP)
        one = page.locator(".daisy-nav a", has_text="One")
        assert not one.is_visible()

        group.click()
        assert group.get_attribute("aria-expanded") == "true"
        assert one.is_visible()

        group.click()
        assert group.get_attribute("aria-expanded") == "false"
        assert not one.is_visible()

    @GROUPS
    def test_clicking_a_group_stays_on_the_page(
        self, app: SphinxTestApp, open_page: Open
    ) -> None:
        page = open_page(app, "index.html")
        address = page.url

        page.locator(GROUP).click()

        assert page.url == address
