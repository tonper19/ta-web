"""The site's words: every language complete, the legal facts right, nothing stale."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "site"))
import content  # noqa: E402


def _leaves(value, path=""):
    """Every text in a nested structure, with where it lives."""
    if isinstance(value, dict):
        for key, inner in value.items():
            yield from _leaves(inner, f"{path}.{key}")
    elif isinstance(value, (list, tuple)):
        for i, inner in enumerate(value):
            yield from _leaves(inner, f"{path}[{i}]")
    else:
        yield path, value


class ContentTest(unittest.TestCase):
    def test_the_four_languages_tony_chose(self):
        self.assertEqual(list(content.LANGUAGES), ["en", "es", "de", "it"])

    def test_every_language_has_exactly_the_same_texts(self):
        shape = sorted(p for p, _ in _leaves(content.TEXT["en"]))
        for lang in content.LANGUAGES:
            with self.subTest(lang=lang):
                self.assertEqual(sorted(p for p, _ in _leaves(content.TEXT[lang])), shape)

    def test_no_text_is_empty(self):
        for lang in content.LANGUAGES:
            for path, value in _leaves(content.TEXT[lang]):
                with self.subTest(lang=lang, path=path):
                    self.assertTrue(str(value).strip(), f"{lang}{path} is empty")

    def test_translations_are_not_left_in_english(self):
        """A text identical to the English one is a translation that was forgotten."""
        allowed = {"Diamond Core", "39,000+", "25", "9", "6", "Technology Artisans SRL"}
        english = dict(_leaves(content.TEXT["en"]))
        for lang in ("es", "de", "it"):
            for path, value in _leaves(content.TEXT[lang]):
                if english[path] in allowed or len(str(value)) < 12:
                    continue
                with self.subTest(lang=lang, path=path):
                    self.assertNotEqual(value, english[path])

    def test_the_company_facts_belgian_law_requires(self):
        self.assertEqual(content.COMPANY["name"], "Technology Artisans SRL")
        self.assertEqual(content.COMPANY["address"], "Avenue Edouard Kufferath 20, 1020 Brussels, Belgium")
        self.assertEqual(content.COMPANY["vat"], "BE 0821.323.942")

    def test_messages_go_to_the_address_tony_reads(self):
        self.assertEqual(content.CONTACT_TO, "info@diamondcore.app")

    def test_the_old_legal_form_is_gone(self):
        for lang in content.LANGUAGES:
            for path, value in _leaves(content.TEXT[lang]):
                self.assertNotIn("SPRL", str(value), f"{lang}{path}")

    def test_the_sport_is_named_at_the_top_and_in_about_us(self):
        """Tony, 2026-12-16: the site never said which sports Diamond Core manages.

        The line above the headline, the line under it and "About us" each name
        baseball and softball, in every language.
        """
        # Spanish spells the two sports its own way; the other three use the English words.
        words = {"en": ("baseball", "softball"), "es": ("béisbol", "sóftbol"),
                 "de": ("baseball", "softball"), "it": ("baseball", "softball")}
        for lang in content.LANGUAGES:
            text = content.TEXT[lang]
            for where in (text["hero"]["kicker"], text["hero"]["sub"], text["about"]["p2"]):
                with self.subTest(lang=lang, text=where[:40]):
                    for word in words[lang]:
                        self.assertIn(word, where.lower())


if __name__ == "__main__":
    unittest.main()
