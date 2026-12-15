"""Tests for scripts/task_clock.py: the task clock must measure, never invent."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLOCK = ROOT / "scripts" / "task_clock.py"
CLOCK_SH = ROOT / "scripts" / "task_clock.sh"
HOOK = ROOT / ".claude" / "hooks" / "task_clock.py"


class TaskClockTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.state = Path(self.tmp.name) / "clock"

    def tearDown(self):
        self.tmp.cleanup()

    def run_clock(self, *args, now=None, program=None):
        env = dict(os.environ, TASK_CLOCK_FILE=str(self.state), TZ="UTC")
        if now:
            env["TASK_CLOCK_NOW"] = now
        cmd = [sys.executable, str(program or CLOCK), *args]
        if program == CLOCK_SH:
            cmd = ["bash", str(CLOCK_SH), *args]
        return subprocess.run(cmd, env=env, capture_output=True, text=True)

    def test_start_then_line_measures_duration(self):
        self.run_clock("start", now="2026-12-15 14:26:33")
        out = self.run_clock("line", now="2026-12-15 14:44:36")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(
            out.stdout.strip(),
            "**Started:** 2026-12-15 14:26:33 · **Finished:** 2026-12-15 14:44:36"
            " · **Duration:** 00:18:03",
        )

    def test_stop_prints_banner_with_hms_and_total_seconds(self):
        self.run_clock("start", now="2026-12-15 10:00:00")
        out = self.run_clock("stop", now="2026-12-15 11:02:03")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("TASK FINISHED", out.stdout)
        self.assertIn("01:02:03", out.stdout)
        self.assertIn("3723 seconds", out.stdout)

    def test_line_after_stop_keeps_the_finish_time(self):
        self.run_clock("start", now="2026-12-15 10:00:00")
        self.run_clock("stop", now="2026-12-15 10:00:10")
        out = self.run_clock("line", now="2026-12-15 23:59:59")
        self.assertIn("**Finished:** 2026-12-15 10:00:10", out.stdout)
        self.assertIn("**Duration:** 00:00:10", out.stdout)

    def test_start_does_not_reset_a_running_clock(self):
        self.run_clock("start", now="2026-12-15 10:00:00")
        self.run_clock("start", now="2026-12-15 10:30:00")
        out = self.run_clock("line", now="2026-12-15 11:00:00")
        self.assertIn("**Duration:** 01:00:00", out.stdout)

    def test_start_at_an_earlier_measured_time(self):
        self.run_clock("start", "--at", "2026-12-15 09:00:00", now="2026-12-15 10:00:00")
        out = self.run_clock("line", now="2026-12-15 10:00:00")
        self.assertIn("**Duration:** 01:00:00", out.stdout)

    def test_duration_over_24_hours_is_not_wrapped(self):
        self.run_clock("start", now="2026-12-15 10:00:00")
        out = self.run_clock("line", now="2026-12-16 11:00:00")
        self.assertIn("**Duration:** 25:00:00", out.stdout)

    def test_line_without_a_clock_fails_loudly(self):
        out = self.run_clock("line", now="2026-12-15 10:00:00")
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("No task clock", out.stderr)

    def test_unknown_command_fails_loudly(self):
        out = self.run_clock("banana")
        self.assertNotEqual(out.returncode, 0)

    def test_shell_wrapper_runs_the_same_clock(self):
        self.run_clock("start", now="2026-12-15 10:00:00", program=CLOCK_SH)
        out = self.run_clock("line", now="2026-12-15 10:00:05", program=CLOCK_SH)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("**Duration:** 00:00:05", out.stdout)

    def test_hook_starts_a_clock_then_reports_elapsed_time(self):
        first = self.run_clock(now="2026-12-15 10:00:00", program=HOOK)
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertIn("TASK STARTED", first.stdout)
        second = self.run_clock(now="2026-12-15 10:05:00", program=HOOK)
        self.assertIn("running for 00:05:00", second.stdout)


if __name__ == "__main__":
    unittest.main()
