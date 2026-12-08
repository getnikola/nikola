"""Test relative links produced by Nikola.url_replacer."""

import pytest

from nikola import Nikola


@pytest.fixture(scope="module")
def site():
    return Nikola(
        TRANSLATIONS={"en": ""},
        SITE_URL="https://example.com/",
        BASE_URL="https://example.com/",
    )


@pytest.mark.parametrize(
    "src, dst, expected",
    [
        # Issue #3646: a fragment on the index of the directory containing
        # src must not become a bare fragment pointing to src itself.
        ("/other-page.html", "/#some-anchor", ".#some-anchor"),
        ("/blog/page.html", "/blog/#some-anchor", ".#some-anchor"),
        ("/other-page.html", "/?q=1#some-anchor", ".?q=1#some-anchor"),
        # When src is the index of that directory, a bare fragment is right.
        ("/index.html", "/#some-anchor", "#some-anchor"),
        ("/", "/#some-anchor", "#some-anchor"),
        ("/blog/index.html", "/blog/#some-anchor", "#some-anchor"),
        ("/blog/", "/blog/#some-anchor", "#some-anchor"),
        # Links without a fragment and links to other directories.
        ("/other-page.html", "/", "."),
        ("/other-page.html", "/?q=1", ".?q=1"),
        ("/index.html", "/", "."),
        ("/dir/page.html", "/#some-anchor", "../#some-anchor"),
        ("/other-page.html", "/other-page.html#some-anchor", "other-page.html#some-anchor"),
        ("/other-page.html", "#some-anchor", "#some-anchor"),
    ],
)
def test_url_replacer_relative_links(site, src, dst, expected):
    assert site.url_replacer(src, dst, url_type="rel_path") == expected


def test_url_replacer_custom_index_file():
    site = Nikola(
        TRANSLATIONS={"en": ""},
        SITE_URL="https://example.com/",
        BASE_URL="https://example.com/",
        INDEX_FILE="default.html",
    )
    assert site.url_replacer("/default.html", "/#some-anchor", url_type="rel_path") == "#some-anchor"
    assert site.url_replacer("/index.html", "/#some-anchor", url_type="rel_path") == ".#some-anchor"
