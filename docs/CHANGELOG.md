# Changelog

## Task 4 — DigitalOcean website server destroyed

**Started:** 2026-12-15 18:23:18 · **Finished:** 2026-12-15 18:31:33 · **Duration:** 00:08:15

- Before deleting, checked from the DigitalOcean panel and from outside:
  `ubuntu-techart` (64.225.75.149) had only ports 22 and 80 open, served
  only technology-artisans.eu, had no extra disks or snapshots, and nothing
  else of Tony's pointed to it. Its files could not be inspected.
- With Tony's explicit choice ("delete now, no copy"), the server was
  destroyed. It no longer answers; the holding page is unaffected.
- DigitalOcean keeps its 4 weekly backups until about 2027-01-10.
- The other servers in the same account (`metabase.sabr`, `ubuntu1`) and
  its managed database belong to other projects and were not touched.
- Docs updated: `SITE_TECHNICAL_INFO.md`, `PROJECT_STATUS.md`,
  `NEW_SITE_PLAN.md`. Tests: 3 more in `tests/test_project_docs.py`.

## Task 3 — Old site offline, holding page live, one.com account mapped

**Started:** 2026-12-15 17:56:18 · **Finished:** 2026-12-15 18:21:17 · **Duration:** 00:24:59

- one.com account checked with Tony logged in: the domain is part of the
  yearly "Beginner" hosting plan and renews automatically (current period
  ends 2027-08-17); web hosting with a free padlock is already paid for.
- With Tony's approval, the four name records that sent the site to the
  DigitalOcean server were deleted. The old site is offline.
- `holding/index.html`: a one-page holding site (company name, "new site
  on its way", info@ address), uploaded to the one.com web space; the 2020
  draft there was renamed `index-2020.html`, not deleted.
- `docs/SITE_TECHNICAL_INFO.md` rewritten with the account facts, without
  private details (the repository is public); `docs/NEW_SITE_PLAN.md` and
  `docs/PROJECT_STATUS.md` updated.
- Found: SPF and DMARC are shown "on" in the panel but are not published;
  two-step login is off.
- Tests: `tests/test_holding_page.py` (6) and the opt-in end-to-end check
  `tests/test_live_site.py` (passes against the live site).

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
