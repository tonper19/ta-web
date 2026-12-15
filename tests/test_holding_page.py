"""Tests for the holding page shown at technology-artisans.eu until the new site exists."""

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "holding" / "index.html"


class _Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text = []
        self.links = []
        self.sources = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            self.links.append(attrs.get("href", ""))
        for key in ("src", "href"):
            if tag in ("script", "img", "link") and attrs.get(key):
                self.sources.append(attrs[key])

    def handle_data(self, data):
        self.text.append(data)


class HoldingPageTest(unittest.TestCase):
    def setUp(self):
        self.html = PAGE.read_text(encoding="utf-8")
        self.page = _Collector()
        self.page.feed(self.html)
        self.text = " ".join(" ".join(self.page.text).split())

    def test_names_the_company_with_its_current_legal_form(self):
        self.assertIn("Technology Artisans SRL", self.text)
        self.assertNotIn("SPRL", self.html)

    def test_says_a_new_site_is_coming(self):
        self.assertIn("new site", self.text.lower())

    def test_gives_a_working_contact_address(self):
        self.assertIn("mailto:info@technology-artisans.eu", self.page.links)

    def test_has_no_placeholder_latin(self):
        for word in ("lorem", "ipsum", "doctrina", "consequat"):
            self.assertNotIn(word, self.html.lower())

    def test_is_one_self_contained_file(self):
        """Nothing loaded from elsewhere: no tracker, no font, no stylesheet file."""
        self.assertEqual(self.page.sources, [])
        self.assertNotRegex(self.html, r"https?://(?!technology-artisans\.eu)")

    def test_is_a_proper_page_for_phones_and_search_engines(self):
        self.assertTrue(self.html.lstrip().lower().startswith("<!doctype html>"))
        self.assertIn('<html lang="en">', self.html)
        self.assertIn('charset="utf-8"', self.html.lower())
        self.assertIn('name="viewport"', self.html)
        self.assertRegex(self.html, re.compile(r"<title>[^<]+</title>"))


if __name__ == "__main__":
    unittest.main()
