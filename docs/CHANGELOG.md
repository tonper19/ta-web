# Changelog

## Task 2 — Plan for the new site, and Diamond Core kept in view

**Started:** 2026-12-15 17:39:04 · **Finished:** 2026-12-15 17:40:27 · **Duration:** 00:01:23

- `docs/NEW_SITE_PLAN.md`: five steps from "know what we own" to "switch
  off DigitalOcean", with the decisions taken and the ones still open.
- `CLAUDE.md`: Diamond Core is the reason the site exists; its folder and
  infrastructure documents are named, read-only from here.
- `docs/PROJECT_STATUS.md`: DigitalOcean leaves the project; account
  unknowns listed.
- Tests: 2 more in `tests/test_project_docs.py` (17 in total).

## Task 1 — Rule book, task clock and the technical facts for the new site

**Started:** 2026-12-15 17:24:19 · **Finished:** 2026-12-15 17:29:07 · **Duration:** 00:04:48

- `CLAUDE.md`: Tony's working rules, word for word, plus a table of what
  they mean in this repository (`master` branch, standard Python tests).
- `docs/SITE_TECHNICAL_INFO.md`: domain, name records, email and hosting
  facts the new site must use. Key finding: one.com holds the domain, the
  name records and the email; the live pages come from a DigitalOcean
  server running a 2020 Django application, not from this repository.
- `scripts/task_clock.sh` / `scripts/task_clock.py`: measured task times
  (start, status, stop banner, changelog line). The clock is kept in the
  shared `.git` folder, so it never shows as a changed file.
- `.claude/hooks/task_clock.py` + `.claude/settings.json`: starts the clock
  on every prompt, or reports how long the task has been running.
- `docs/PROJECT_STATUS.md`: first status page.
- Tests: `tests/test_task_clock.py` (10) and `tests/test_project_docs.py` (5).
