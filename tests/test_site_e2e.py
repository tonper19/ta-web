"""The pages in a real browser (Playwright, Chromium), against a stand-in for Diamond Core.

Tony approved Playwright on 2026-12-15, the tool Diamond Core already uses. It is
borrowed from Diamond Core's setup on this Mac, so the normal suite (plain python3)
skips this file and says why. Run it with:

    /Users/tony/development/diamond-core/.venv/bin/python -m unittest tests.test_site_e2e

The site is built with Diamond Core's two addresses pointing at a small stand-in
served on another port of this Mac — another origin, so the browser applies its
cross-site rules exactly as it will between technology-artisans.eu and
diamondcore.app. Cloudflare's human check is left out: nothing here touches the
internet.
"""

import json
import re
import shutil
import sys
import tempfile
import threading
import unittest
from functools import partial
from http.server import BaseHTTPRequestHandler, HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))

try:
    from playwright.sync_api import expect, sync_playwright
except ImportError:  # the normal suite runs without Playwright
    sync_playwright = None


class FakeDiamondCore(BaseHTTPRequestHandler):
    """Answers like Diamond Core's two doors; each test sets what it answers."""
    site_origin = ""
    numbers_status = 200
    numbers = {"games": 50000, "countries": 31, "languages": 9, "disciplines": 6}
    contact_status = 200
    received = []
    slips = []

    def log_message(self, *args):
        pass

    def _cors(self):
        if self.headers.get("Origin") == self.site_origin:
            self.send_header("Access-Control-Allow-Origin", self.site_origin)
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Vary", "Origin")

    def _json(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self._cors()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self):
        if self.path.startswith("/visit?"):
            from urllib.parse import parse_qs, urlsplit
            type(self).slips.append({k: v[0] for k, v in parse_qs(urlsplit(self.path).query).items()})
            self.send_response(204)
            self._cors()
            self.end_headers()
        elif self.path == "/numbers":
            cls = type(self)
            self._json(cls.numbers_status, cls.numbers if cls.numbers_status == 200 else {"ok": False})
        else:
            self._json(404, {})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        type(self).received.append(json.loads(self.rfile.read(length) or b"{}"))
        status = type(self).contact_status
        self._json(status, {"ok": status == 200})


def _serve(handler):
    server = HTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


@unittest.skipUnless(sync_playwright, "needs Playwright: run with Diamond Core's .venv python (see the docstring)")
class SiteInTheBrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import build
        cls.tmp = Path(tempfile.mkdtemp())
        cls.dc = _serve(FakeDiamondCore)
        dc = f"http://127.0.0.1:{cls.dc.server_port}"
        build.build(cls.tmp / "dist", contact_endpoint=f"{dc}/contact",
                    numbers_endpoint=f"{dc}/numbers", turnstile_key="",
                    visit_endpoint=f"{dc}/visit")
        quiet = type("Quiet", (SimpleHTTPRequestHandler,), {"log_message": lambda *a: None})
        cls.site = _serve(partial(quiet, directory=str(cls.tmp / "dist")))
        cls.base = f"http://127.0.0.1:{cls.site.server_port}"
        FakeDiamondCore.site_origin = cls.base
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
        for server in (cls.site, cls.dc):
            server.shutdown()
            server.server_close()
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def setUp(self):
        FakeDiamondCore.numbers_status = 200
        FakeDiamondCore.contact_status = 200
        FakeDiamondCore.received = []
        FakeDiamondCore.slips = []

    def open(self, page_name, locale="en-GB"):
        context = self.browser.new_context(locale=locale)
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(f"{self.base}/{page_name}")
        return page

    def fill(self, page):
        page.fill('input[name="name"]', "Ana Example")
        page.fill('input[name="organisation"]', "Federación Ejemplo")
        page.fill('input[name="email"]', "ana@example.org")
        page.fill('textarea[name="message"]', "We would like a demonstration.")
        page.check('input[name="consent"]')

    # The numbers

    def test_the_numbers_come_live_from_diamond_core_in_each_language(self):
        page = self.open("index.html")
        expect(page.locator('[data-number="games"]')).to_have_text("50,000")
        expect(page.locator('[data-number="countries"]')).to_have_text("31")
        page = self.open("de.html", locale="de-DE")
        expect(page.locator('[data-number="games"]')).to_have_text("50.000")

    def test_when_diamond_core_does_not_answer_the_printed_numbers_stay(self):
        FakeDiamondCore.numbers_status = 503
        page = self.open("index.html")
        page.wait_for_load_state("networkidle")
        expect(page.locator('[data-number="games"]')).to_have_text("40,652")

    # The form

    def test_a_good_message_is_handed_over_and_the_visitor_thanked(self):
        page = self.open("es.html", locale="es-ES")
        self.fill(page)
        page.click('#contact-form button[type="submit"]')
        expect(page.locator("#form-sent")).to_be_visible()
        expect(page.locator("#form-sent")).to_contain_text("Gracias")
        sent = FakeDiamondCore.received[-1]
        self.assertEqual((sent["name"], sent["email"], sent["lang"], sent["consent"], sent["website"]),
                         ("Ana Example", "ana@example.org", "es", "yes", ""))
        self.assertEqual(sent["organisation"], "Federación Ejemplo")
        self.assertTrue(sent["started"].isdigit())
        self.assertIn("turnstile", sent)
        expect(page.locator('input[name="name"]')).to_have_value("")

    def test_empty_fields_are_marked_and_nothing_is_sent(self):
        page = self.open("index.html")
        page.click('#contact-form button[type="submit"]')
        expect(page.locator("#form-invalid")).to_be_visible()
        expect(page.locator('input[name="email"]')).to_have_attribute("aria-invalid", "true")
        self.assertEqual(FakeDiamondCore.received, [])

    def test_diamond_core_refusing_the_fields_says_check_them(self):
        FakeDiamondCore.contact_status = 400
        page = self.open("index.html")
        self.fill(page)
        page.click('#contact-form button[type="submit"]')
        expect(page.locator("#form-invalid")).to_be_visible()

    def test_a_failure_tells_the_visitor_where_to_write_instead(self):
        for status in (500, 403, 429):
            FakeDiamondCore.contact_status = status
            page = self.open("index.html")
            self.fill(page)
            page.click('#contact-form button[type="submit"]')
            failed = page.locator("#form-failed")
            expect(failed).to_be_visible()
            expect(failed.locator('a[href="mailto:info@diamondcore.app"]')).to_be_visible()
            expect(page.locator("#form-sent")).to_be_hidden()

    def test_diamond_core_unreachable_is_said_too(self):
        page = self.open("index.html")
        page.route("**/contact", lambda route: route.abort())
        self.fill(page)
        page.click('#contact-form button[type="submit"]')
        expect(page.locator("#form-failed")).to_be_visible()

    # The visitor log

    def test_every_page_view_hands_diamond_core_a_visit_slip(self):
        page = self.open("de.html", locale="de-DE")
        page.wait_for_load_state("networkidle")
        page.click('footer a[href="privacy-de.html"]')
        page.wait_for_load_state("networkidle")
        pages = [s["page"] for s in FakeDiamondCore.slips]
        self.assertEqual(pages, ["de.html", "privacy-de.html"])
        first, second = FakeDiamondCore.slips
        self.assertEqual(first["lang"], "de-DE")
        self.assertRegex(first["screen"], r"^\d+x\d+$")
        self.assertEqual(first.get("from", ""), "")
        self.assertEqual(second["from"], f"{self.base}/de.html")

    # The languages

    def test_a_spanish_browser_is_sent_to_the_spanish_page_once(self):
        page = self.open("index.html", locale="es-ES")
        expect(page).to_have_url(f"{self.base}/es.html")
        page.click('.langs a[data-lang="en"]')
        expect(page).to_have_url(f"{self.base}/index.html")
        page.goto(f"{self.base}/index.html")
        expect(page).to_have_url(f"{self.base}/index.html")

    def test_the_visitor_sees_baseball_and_softball_before_scrolling(self):
        # Spanish spells the two sports its own way.
        for page_name, locale, words in (("index.html", "en-GB", ("baseball", "softball")),
                                         ("es.html", "es-ES", ("béisbol", "sóftbol")),
                                         ("de.html", "de-DE", ("baseball", "softball")),
                                         ("it.html", "it-IT", ("baseball", "softball"))):
            with self.subTest(page=page_name):
                page = self.open(page_name, locale=locale)
                for selector in (".kicker", ".sub"):
                    line = page.locator(selector).first
                    expect(line).to_be_in_viewport()
                    for word in words:
                        expect(line).to_contain_text(word, ignore_case=True)

    def test_the_new_home_page_picture_loads_beside_the_headline(self):
        # Tony, 2026-12-28: the picture is Diamond Core's current home page.
        page = self.open("index.html", locale="en-GB")
        picture = page.locator(".hero .shot img")
        expect(picture).to_be_in_viewport()
        size = picture.evaluate("img => [img.complete, img.naturalWidth, img.naturalHeight]")
        self.assertEqual(size, [True, 1400, 749])
        expect(picture).to_have_attribute("alt", re.compile("being played now"))

    def test_the_privacy_page_opens_from_the_footer(self):
        page = self.open("it.html", locale="it-IT")
        page.click('footer a[href="privacy-it.html"]')
        expect(page.locator("h1")).to_have_text("Informativa sulla privacy")


if __name__ == "__main__":
    unittest.main()
