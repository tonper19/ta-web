"""The built pages: one per language, linked to each other, with the form and the legal footer."""

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html import escape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
import content  # noqa: E402

PAGES = {"en": "index.html", "es": "es.html", "de": "de.html", "it": "it.html"}
PRIVACY = {"en": "privacy.html", "es": "privacy-es.html", "de": "privacy-de.html", "it": "privacy-it.html"}


class _Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def handle_data(self, data):
        self.text.append(data)

    def all(self, tag, **wanted):
        return [a for t, a in self.tags if t == tag and all(a.get(k) == v for k, v in wanted.items())]


class BuildTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.out = Path(cls.tmp) / "dist"
        result = subprocess.run([sys.executable, str(ROOT / "site" / "build.py"), str(cls.out)],
                                capture_output=True, text=True)
        if result.returncode:
            raise AssertionError(f"build failed: {result.stderr}")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    def page(self, name):
        parsed = _Page()
        html = (self.out / name).read_text(encoding="utf-8")
        parsed.feed(html)
        return html, parsed

    def test_the_build_makes_every_file_and_nothing_else(self):
        expected = set(PAGES.values()) | set(PRIVACY.values()) | {
            "style.css", "site.js", "logo.png", "diamond-core.jpg",
            "robots.txt", "sitemap.xml"}
        self.assertEqual({p.name for p in self.out.iterdir()}, expected)

    def test_each_page_speaks_its_language(self):
        for lang, name in {**PAGES}.items():
            with self.subTest(lang=lang):
                html, _ = self.page(name)
                self.assertIn(f'<html lang="{lang}">', html)
                # The page writes text the web way ("&" becomes "&amp;"), so compare that form.
                self.assertIn(escape(content.TEXT[lang]["hero"]["kicker"], quote=False), html)

    def test_each_page_links_to_all_four_languages(self):
        for name in PAGES.values():
            _, page = self.page(name)
            hreflangs = {a["hreflang"]: a["href"] for a in page.all("link", rel="alternate")}
            self.assertEqual(hreflangs, {**{l: f"https://technology-artisans.eu/{n}".replace("/index.html", "/")
                                            for l, n in PAGES.items()},
                                         "x-default": "https://technology-artisans.eu/"})

    def test_the_form_hands_the_message_to_diamond_core_with_every_field(self):
        for lang, name in PAGES.items():
            with self.subTest(lang=lang):
                _, page = self.page(name)
                form = page.all("form", id="contact-form")
                self.assertEqual(form[0]["data-endpoint"], content.CONTACT_ENDPOINT)
                self.assertTrue(content.CONTACT_ENDPOINT.startswith("https://diamondcore.app/"))
                self.assertNotIn("action", form[0], "without the page's script the form must not leave the site")
                names = {a.get("name") for t, a in page.tags if t in ("input", "textarea")}
                self.assertTrue({"name", "organisation", "email", "message", "consent",
                                 "website", "lang", "started"} <= names)
                self.assertEqual(page.all("input", name="lang")[0]["value"], lang)

    def test_the_trap_field_is_hidden_from_people(self):
        _, page = self.page("index.html")
        trap = page.all("input", name="website")[0]
        self.assertEqual(trap.get("tabindex"), "-1")
        self.assertEqual(trap.get("autocomplete"), "off")

    def test_every_page_carries_the_legal_facts_and_its_privacy_page(self):
        for lang, name in PAGES.items():
            html, page = self.page(name)
            for fact in content.COMPANY.values():
                self.assertIn(fact, html)
            self.assertTrue(page.all("a", href=PRIVACY[lang]), f"{name} has no privacy link")

    def test_privacy_pages_name_who_handles_the_messages(self):
        for name in PRIVACY.values():
            html, _ = self.page(name)
            for who in ("one.com", "Diamond Core", "Hetzner", "Brevo", "Cloudflare", "Google"):
                self.assertIn(who, html, f"{name} does not name {who}")
            self.assertIn(content.CONTACT_TO, html)

    def test_the_page_script_says_every_outcome_to_the_visitor(self):
        script = (self.out / "site.js").read_text()
        for outcome in ("sent", "invalid", "failed"):
            self.assertIn(f'"form-{outcome}"', script)
        for lang, name in PAGES.items():
            _, page = self.page(name)
            for outcome in ("sent", "invalid", "failed"):
                self.assertTrue(page.all("p", id=f"form-{outcome}"), f"{name}: no {outcome} message")

    def test_a_failed_send_shows_the_address_to_write_to(self):
        for lang, name in PAGES.items():
            html, _ = self.page(name)
            failed = html.split('id="form-failed"', 1)[1].split("</p>", 1)[0]
            self.assertIn(f"mailto:{content.CONTACT_TO}", failed)

    def test_nothing_is_loaded_from_another_website_but_the_human_check(self):
        for name in list(PAGES.values()) + list(PRIVACY.values()):
            _, page = self.page(name)
            for tag, attrs in page.tags:
                for key in ("src",):
                    value = attrs.get(key) or ""
                    if value == content.TURNSTILE_SCRIPT:
                        continue
                    self.assertFalse(value.startswith(("http:", "https:", "//")), f"{name}: {value}")
                if tag == "link" and attrs.get("rel") == "stylesheet":
                    self.assertFalse(attrs["href"].startswith(("http", "//")))

    def test_links_to_diamond_core_are_secure(self):
        html, _ = self.page("index.html")
        self.assertIn('href="https://diamondcore.app"', html)
        self.assertNotRegex(html, r'href="http://')

    def test_images_have_descriptions(self):
        for name in PAGES.values():
            _, page = self.page(name)
            for attrs in page.all("img"):
                self.assertTrue(attrs.get("alt"), f"{name}: image without alt text")
                self.assertTrue(attrs.get("width") and attrs.get("height"))

    def test_sitemap_lists_the_four_pages(self):
        sitemap = (self.out / "sitemap.xml").read_text()
        self.assertEqual(len(re.findall(r"<loc>", sitemap)), 4)

    def test_the_numbers_are_printed_in_each_language_and_marked_for_the_live_ones(self):
        expected = {"en": "40,652", "es": "40.652", "de": "40.652", "it": "40.652"}
        for lang, name in PAGES.items():
            with self.subTest(lang=lang):
                html, page = self.page(name)
                self.assertEqual(page.all("section", id="numbers")[0]["data-endpoint"],
                                 content.NUMBERS_ENDPOINT)
                marked = [a["data-number"] for t, a in page.tags if "data-number" in a]
                self.assertEqual(marked, list(content.NUMBER_KEYS))
                self.assertIn(f'data-number="games">{expected[lang]}<', html)

    def test_the_form_carries_the_human_check_in_its_language(self):
        for lang, name in PAGES.items():
            with self.subTest(lang=lang):
                _, page = self.page(name)
                box = page.all("div", **{"class": "cf-turnstile"})
                self.assertEqual(box[0]["data-sitekey"], content.TURNSTILE_SITE_KEY)
                self.assertEqual(box[0]["data-language"], lang)
                self.assertTrue(page.all("script", src=content.TURNSTILE_SCRIPT))

    def test_the_privacy_pages_do_not_load_the_human_check(self):
        for name in PRIVACY.values():
            _, page = self.page(name)
            self.assertFalse(page.all("script", src=content.TURNSTILE_SCRIPT))

    def test_every_page_hands_diamond_core_a_visit_slip(self):
        for name in list(PAGES.values()) + list(PRIVACY.values()):
            with self.subTest(page=name):
                _, page = self.page(name)
                body = page.all("body")[0]
                self.assertEqual(body["data-visit"], content.VISIT_ENDPOINT)
                self.assertTrue(page.all("script", src="site.js"), f"{name} has no page script")

    def test_the_privacy_pages_say_visits_are_recorded_and_for_how_long(self):
        words = {"privacy.html": ("visit", "90 days"), "privacy-es.html": ("visita", "90 días"),
                 "privacy-de.html": ("Besuch", "90 Tage"), "privacy-it.html": ("visit", "90 giorni")}
        for name, (visit, days) in words.items():
            html, _ = self.page(name)
            self.assertIn(visit, html, name)
            self.assertIn(days, html, name)
            self.assertNotIn("visitor statistics", html)
            self.assertNotIn("Besucherstatistiken", html)


class BuildForTestsTest(unittest.TestCase):
    """The browser tests build the site against a stand-in for Diamond Core, with no outside script."""

    def test_the_addresses_and_the_human_check_can_be_replaced(self):
        sys.path.insert(0, str(ROOT / "site"))
        import build
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dist"
            build.build(out, contact_endpoint="http://127.0.0.1:9/contact",
                        numbers_endpoint="http://127.0.0.1:9/numbers", turnstile_key="",
                        visit_endpoint="http://127.0.0.1:9/visit")
            html = (out / "index.html").read_text()
        self.assertIn('data-endpoint="http://127.0.0.1:9/contact"', html)
        self.assertIn('data-endpoint="http://127.0.0.1:9/numbers"', html)
        self.assertIn('data-visit="http://127.0.0.1:9/visit"', html)
        self.assertNotIn("cf-turnstile", html)
        self.assertNotIn(content.TURNSTILE_SCRIPT, html)


if __name__ == "__main__":
    unittest.main()


class HeroPictureTest(unittest.TestCase):
    """The picture beside the headline is Diamond Core's current home page (Tony, 2026-12-28)."""

    @staticmethod
    def jpeg_size(path):
        data = path.read_bytes()
        i = 2
        while i < len(data):
            marker, length = data[i + 1], int.from_bytes(data[i + 2:i + 4], "big")
            if marker in (0xC0, 0xC1, 0xC2):
                return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
            i += 2 + length
        raise AssertionError(f"no size found in {path}")

    def test_the_page_states_the_real_size_of_the_picture(self):
        width, height = self.jpeg_size(ROOT / "site" / "static" / "diamond-core.jpg")
        self.assertEqual(width, 1400)
        source = (ROOT / "site" / "build.py").read_text(encoding="utf-8")
        self.assertIn(f'src="diamond-core.jpg" alt="{{e(h[\'shot_alt\'])}}" width="{width}" height="{height}"', source)

    def test_the_description_matches_the_new_home_page(self):
        # The new picture shows the day's games and the competitions being played now.
        words = {"en": "being played now", "es": "en juego", "de": "laufenden", "it": "in corso"}
        for lang, word in words.items():
            with self.subTest(lang=lang):
                self.assertIn(word, content.TEXT[lang]["hero"]["shot_alt"])
