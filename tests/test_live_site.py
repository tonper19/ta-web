"""End-to-end check of the live site. Opt-in: it depends on the internet.

Run it with:  LIVE_SITE_CHECK=1 python3 -m unittest tests.test_live_site
"""

import os
import unittest
import urllib.request
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "holding" / "index.html"
ADDRESSES = ["https://technology-artisans.eu/", "https://www.technology-artisans.eu/"]


@unittest.skipUnless(os.environ.get("LIVE_SITE_CHECK"), "live check: set LIVE_SITE_CHECK=1 to run")
class LiveSiteTest(unittest.TestCase):
    def fetch(self, url):
        request = urllib.request.Request(url, headers={"User-Agent": "ta-web-live-check"})
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.status, response.read().decode("utf-8")

    def test_both_addresses_serve_the_holding_page_securely(self):
        expected = PAGE.read_text(encoding="utf-8")
        for url in ADDRESSES:
            with self.subTest(url=url):
                status, body = self.fetch(url)
                self.assertEqual(status, 200)
                self.assertEqual(body, expected, f"{url} does not serve holding/index.html")


if __name__ == "__main__":
    unittest.main()
