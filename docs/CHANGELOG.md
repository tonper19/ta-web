# Changelog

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
