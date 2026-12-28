"""Tests that the project's rule book and logbooks exist and keep their shape."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIMING = re.compile(
    r"^\*\*Started:\*\* \d{4}-\d\d-\d\d \d\d:\d\d:\d\d · "
    r"\*\*Finished:\*\* \d{4}-\d\d-\d\d \d\d:\d\d:\d\d · "
    r"\*\*Duration:\*\* \d\d+:\d\d:\d\d$"
)


class RuleBookTest(unittest.TestCase):
    def test_claude_md_has_every_rule_section(self):
        text = (ROOT / "CLAUDE.md").read_text()
        for heading in [
            "HOW TO TALK TO TONY",
            "EVERY TASK IS TIMED",
            "ENGLISH ONLY, INSIDE THE PROJECT",
            "THE REPOSITORY MUST BE ABSOLUTELY CLEAN",
            "EVERY TASK STARTS IN ITS OWN NEW FOLDER",
            "THE MERGE COMMAND MUST DO THE WHOLE JOB",
            "TEST-DRIVEN DEVELOPMENT",
            "ZERO FAILING TESTS",
            "NOTHING FAILS SILENTLY",
            "NO AI ATTRIBUTION",
            "TASK CLOSURE",
        ]:
            self.assertIn(heading, text, f"CLAUDE.md lost the section: {heading}")

    def test_the_hook_named_in_the_rules_is_registered(self):
        settings = (ROOT / ".claude" / "settings.json").read_text()
        self.assertIn("UserPromptSubmit", settings)
        self.assertIn(".claude/hooks/task_clock.py", settings)


class LogbookTest(unittest.TestCase):
    def test_every_changelog_entry_has_its_timing_line(self):
        lines = (ROOT / "docs" / "CHANGELOG.md").read_text().splitlines()
        headings = [i for i, line in enumerate(lines) if line.startswith("## ")]
        self.assertTrue(headings, "docs/CHANGELOG.md has no entries")
        for i in headings:
            following = next((l for l in lines[i + 1:] if l.strip()), "")
            self.assertRegex(following, TIMING, f"No timing line under: {lines[i]}")

    def test_project_status_exists_with_its_three_parts(self):
        text = (ROOT / "docs" / "PROJECT_STATUS.md").read_text()
        for part in ["## Current state", "## Capabilities", "## Known limitations"]:
            self.assertIn(part, text)


class TechnicalFactsTest(unittest.TestCase):
    def test_the_facts_the_new_site_depends_on_are_recorded(self):
        text = (ROOT / "docs" / "SITE_TECHNICAL_INFO.md").read_text()
        for fact in [
            "ns01.one.com",
            "mx1.pub.mailpod6-cph3.one.com",
            "64.225.75.149",
            "MX records must stay",
        ]:
            self.assertIn(fact.split()[0], text, f"Missing fact: {fact}")
        self.assertIn("three `MX` records must stay", text)


class NewSitePlanTest(unittest.TestCase):
    def test_claude_md_keeps_diamond_core_in_view(self):
        text = (ROOT / "CLAUDE.md").read_text()
        self.assertIn("/Users/tony/development/diamond-core", text)

    def test_the_plan_names_its_steps_and_protects_email(self):
        text = (ROOT / "docs" / "NEW_SITE_PLAN.md").read_text()
        for part in ["## Step 1", "## Step 2", "## Step 3", "## Step 4", "## Step 5"]:
            self.assertIn(part, text)
        self.assertIn("DigitalOcean", text)
        self.assertIn("MX", text)


class DigitalOceanServerDeletedTest(unittest.TestCase):
    """The website server ubuntu-techart was destroyed on 2026-12-15."""

    def test_the_facts_record_the_deletion(self):
        text = (ROOT / "docs" / "SITE_TECHNICAL_INFO.md").read_text()
        self.assertIn("ubuntu-techart", text)
        self.assertIn("destroyed on 2026-12-15", text)
        self.assertNotIn("still has to be deleted", text)
        self.assertNotIn("offline, still running", text)

    def test_the_status_no_longer_lists_it_as_running(self):
        text = (ROOT / "docs" / "PROJECT_STATUS.md").read_text()
        self.assertNotIn("still running and billed", text)

    def test_the_other_servers_in_the_account_are_named_as_out_of_scope(self):
        text = (ROOT / "docs" / "SITE_TECHNICAL_INFO.md").read_text()
        for other in ("metabase.sabr", "ubuntu1"):
            self.assertIn(other, text)


class TheSiteIsLiveTest(unittest.TestCase):
    """The new site went live on 2026-12-15; the notes must not still say otherwise."""

    def test_the_status_says_live_and_nothing_still_waits_for_the_upload(self):
        text = (ROOT / "docs" / "PROJECT_STATUS.md").read_text()
        self.assertIn("live since 2026-12-15", text)
        for stale in ("not uploaded", "Not live until", "shows a holding page"):
            self.assertNotIn(stale, text)

    def test_the_plan_marks_step_5_done(self):
        text = (ROOT / "docs" / "NEW_SITE_PLAN.md").read_text()
        self.assertIn("## Step 5 — Switch over, then switch off — DONE 2026-12-15", text)


class TheSiteIsWatchedTest(unittest.TestCase):
    """Tony, 2026-12-15: "I would like to have a warning if the site is down"."""

    def test_the_outside_watch_is_written_down(self):
        text = (ROOT / "docs" / "SITE_TECHNICAL_INFO.md").read_text()
        self.assertIn("## 9. Watching from outside", text)
        for fact in ("UptimeRobot", "Technology Artisans Website", "every 5 minutes"):
            self.assertIn(fact, text)


class TheVisitorLogWorksTest(unittest.TestCase):
    """15 December 2026, 23:21 UTC: the fixed logbook filed the site's visits."""

    def test_the_status_says_the_visitor_log_works_and_where_to_read_it(self):
        text = (ROOT / "docs" / "PROJECT_STATUS.md").read_text()
        self.assertIn("The visitor log works since 2026-12-15", text)
        self.assertIn("views 16", text)

    def test_the_status_says_the_test_pings_were_removed(self):
        text = (ROOT / "docs" / "PROJECT_STATUS.md").read_text()
        self.assertIn("The 24 test pings (page `check`) were removed", text)
        self.assertNotIn("are the developer's test pings", text)


class TheSportIsNamedTest(unittest.TestCase):
    """16 December 2026: baseball and softball named at the top of the page."""

    def test_the_status_says_the_sport_is_named(self):
        text = (ROOT / "docs" / "PROJECT_STATUS.md").read_text()
        self.assertIn("The sport is named where a visitor looks first", text)

    def test_the_status_says_it_is_live_and_where_the_link_back_is(self):
        text = (ROOT / "docs" / "PROJECT_STATUS.md").read_text()
        self.assertIn("live since 2026-12-16 16:48", text)
        self.assertIn("diamond-core #3033", text)


class TheNewHomePagePictureTest(unittest.TestCase):
    """28 December 2026: the picture beside the headline is Diamond Core's current home page."""

    def test_the_status_says_the_picture_was_changed_and_what_to_upload(self):
        text = (ROOT / "docs" / "PROJECT_STATUS.md").read_text()
        self.assertIn("The picture beside the headline is Diamond Core's current home page", text)
        self.assertIn("`diamond-core.jpg`", text)

    def test_the_status_says_the_picture_is_live(self):
        text = (ROOT / "docs" / "PROJECT_STATUS.md").read_text()
        self.assertIn("live since 2026-12-28 18:57", text)
        self.assertNotIn("To upload after\n  the merge: `diamond-core.jpg`", text)


if __name__ == "__main__":
    unittest.main()
