"""End-to-end check of the live site. Opt-in: it depends on the internet.

Run it with:  LIVE_SITE_CHECK=1 python3 -m unittest tests.test_live_site

It builds the site exactly as it is uploaded and compares every page with what
https://technology-artisans.eu serves, on both addresses; and it asks Diamond
Core's numbers door the way a visitor's browser does.
"""

import json
import os
import sys
import tempfile
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))

PAGES = ["index.html", "es.html", "de.html", "it.html",
         "privacy.html", "privacy-es.html", "privacy-de.html", "privacy-it.html"]


def _fetch(url, origin=None):
    headers = {"User-Agent": "ta-web-live-check"}
    if origin:
        headers["Origin"] = origin
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.status, dict(response.headers), response.read().decode("utf-8")


@unittest.skipUnless(os.environ.get("LIVE_SITE_CHECK"), "live check: set LIVE_SITE_CHECK=1 to run")
class LiveSiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import build
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name) / "dist"
        build.build(cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_page_is_served_as_built_on_both_addresses(self):
        for host in ("https://technology-artisans.eu", "https://www.technology-artisans.eu"):
            for name in PAGES:
                with self.subTest(host=host, page=name):
                    status, _, body = _fetch(f"{host}/{name}")
                    self.assertEqual(status, 200)
                    self.assertEqual(body, (self.out / name).read_text(encoding="utf-8"),
                                     f"{host}/{name} is not the page built from this folder")

    def test_diamond_core_gives_the_numbers_to_this_site(self):
        import content
        status, headers, body = _fetch(content.NUMBERS_ENDPOINT, origin=content.SITE)
        self.assertEqual(status, 200)
        self.assertEqual(headers.get("Access-Control-Allow-Origin"), content.SITE)
        numbers = json.loads(body)
        for key in content.NUMBER_KEYS:
            self.assertGreater(numbers[key], 0, key)


if __name__ == "__main__":
    unittest.main()
