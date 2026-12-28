# Changelog

## Task 14 — The new Diamond Core picture uploaded

**Started:** 2026-12-28 18:53:48 · **Finished:** 2026-12-28 18:58:16 · **Duration:** 00:04:28

Tony: "merged #13, upload it and check".

- Built from master (`c338a6b`); compared with the live site file by file:
  only `diamond-core.jpg`, `index.html`, `es.html`, `de.html`, `it.html`
  differed.
- Tony signed in to one.com himself; the five files were overwritten in the
  File Manager at 18:57 (Lisbon time). The folder still holds 26 items.
- Check: all 14 live files are byte-for-byte the built ones;
  `LIVE_SITE_CHECK=1 python3 -m unittest tests.test_live_site` OK; the page
  seen in Chrome shows the new picture.
- `docs/PROJECT_STATUS.md`. Tests: 1 more in `tests/test_project_docs.py`.

## Task 13 — The new Diamond Core home page beside the headline

**Started:** 2026-12-28 18:50:08 · **Finished:** 2026-12-28 18:52:08 · **Duration:** 00:02:00

Tony: "Change the current picture by the new Diamond Core landing page
picture".

- `site/static/diamond-core.jpg` is now Tony's screenshot of Diamond Core's
  home page (the day's games, the six main sections, "My Teams", "Being
  played now"), with the browser's scroll bar cut off, made 1400 × 749
  (96 KB, was 1400 × 695, 142 KB). The page states the new size.
- Its description for screen readers, in all four languages, now says what
  the new picture shows.
- Tests: `tests/test_site_build.py` (2 new: the stated size is the real one;
  the description matches), `tests/test_site_e2e.py` (1 new: the picture
  loads in full beside the headline), `tests/test_project_docs.py` (1 new).
- Upload after the merge: `diamond-core.jpg` and the four pages
  `index.html`, `es.html`, `de.html`, `it.html` from `dist/`.

## Task 12 — The baseball and softball pages uploaded

**Started:** 2026-12-16 16:45:18 · **Finished:** 2026-12-16 16:49:54 · **Duration:** 00:04:36

Tony: "merged #11, upload the pages to one.com and check".

- Built from master (`5fb01ec`); compared with the live site file by file:
  only `index.html`, `es.html`, `de.html`, `it.html` differed.
- The one.com File Manager first would not load (empty folder, Upload
  switched off, "Connecting… Retry" in the panel). On Tony's "try again" it
  worked: the four pages were overwritten at 16:48 (Lisbon time).
- Check: the four live pages are byte-for-byte the built ones;
  `LIVE_SITE_CHECK=1 python3 -m unittest tests.test_live_site` OK.
- Diamond Core #3033 (the footer link back here) was merged at 16:27 UTC
  and seen live on diamondcore.app and fcbs.diamondcore.app.
- `docs/PROJECT_STATUS.md`. Tests: 1 more in `tests/test_project_docs.py`.

## Task 11 — Baseball and softball named at the top of the page

**Started:** 2026-12-16 15:30:45 · **Finished:** 2026-12-16 16:10:38 · **Duration:** 00:39:53

Tony: "nowhere mentions what type of sports Diamond Core manages: baseball and
softball"; wording approved, "Italian is one of the languages, not to be
forgotten".

- In English, Spanish, German and Italian: the line above the headline ends
  "· Baseball & softball" (kept on one line), the line under the headline
  starts "League management for baseball and softball.", and "About us" says
  "Diamond Core, our platform for baseball and softball federations, …".
- Diamond Core's footer now links back here ("A product of Technology
  Artisans SRL"), in its own pull request.
- Tests: `tests/test_site_content.py` (1 new), `tests/test_site_e2e.py`
  (1 new: the four pages, read in a browser before scrolling),
  `tests/test_project_docs.py` (1 new). `tests/test_site_build.py` compared
  raw text with the page; it now compares the page's own form ("&" is
  written "&amp;").
- Upload after the merge: the four pages `index.html`, `es.html`, `de.html`,
  `it.html` from `dist/`.

## Task 10 — The 24 test pings removed from the visitor log

**Started:** 2026-12-16 08:49:07 · **Finished:** 2026-12-16 08:50:00 · **Duration:** 00:00:53

Tony: "remove the 24 test pings".

- On the server, in Diamond Core's Visitors Logbook, the 24 rows of page
  `check` in `company_site_visits` were deleted in one step that refused to
  finish unless exactly 24 went. 15 real visits remain (2026-12-15 21:47 to
  2026-12-16 06:24, Spanish time). They cannot come back: the filing moves
  forward with a mark and never rereads old lines.
- The Mac's copy shows the change after the next hourly run (at :05).
- `docs/PROJECT_STATUS.md`. Tests: 1 more in `tests/test_project_docs.py`.

## Task 9 — Everything finished: the visitor log works, UptimeRobot tells the truth

**Started:** 2026-12-15 23:15:25 · **Finished:** 2026-12-15 23:34:26 · **Duration:** 00:19:01

Tony: "go ahead with the proper fix and finish EVERYTHING. Pause the 4
false-alarm UptimeRobot checks, yes".

- Diamond Core's fixed logbook program (#3028) installed and run once by hand
  (5 min 48 s, no problem): the site's visits are filed in
  `company_site_visits` — 32 that day, of which 24 are test pings of page
  `check` — and the Mac's copy has all 19 views, views 1 and 5 back.
- UptimeRobot: Diamond Core's four checks that were falsely red for 54 days
  paused; 10 up, 4 paused, 0 down; "Technology Artisans Website" up.
- Diamond Core's record: diamond-core #3029.
- `docs/PROJECT_STATUS.md`. Tests: 1 more in `tests/test_project_docs.py`.

## Task 8 — Visitor log live on the site; an outside watch; the logbook jam

**Started:** 2026-12-15 20:39:33 · **Finished:** 2026-12-15 22:44:20 · **Duration:** 02:04:47

- Uploaded the 9 changed files (eight pages and `site.js`) through the one.com
  File Manager at 20:40; live check green. The slip door on diamondcore.app
  answered 204 from the end of Diamond Core's deployment; two test visits were
  seen in Diamond Core's front-door log at 20:47.
- Tony: "I would like to have a warning if the site is down". Added the
  UptimeRobot check "Technology Artisans Website" (https://technology-artisans.eu,
  every 5 minutes, e-mail to Tony): first result "Up". Found on the way: four
  Diamond Core checks red for about 54 days — the front pages refused (403) by
  Diamond Core's fake-origin rule of 22 October 2026 and the Coolify port check;
  the sites' Health checks are green. Left untouched, reported to Tony.
- The Diamond Core logbook program installed with the visitor log jammed the
  hourly run (it rebuilt every view on the 10 GB logbook). With Tony's yes it
  was stopped and the previous program restored; nothing was lost. The proper
  fix — views made only in the copy for the Mac — is diamond-core #3028; until
  it is installed, the company site's visits are recorded in the logbook's
  main visits table but not yet in `company_site_visits`.
- `docs/SITE_TECHNICAL_INFO.md` section 9 (the outside watch and where to read
  the visits); `docs/PROJECT_STATUS.md`. Tests: 1 more in
  `tests/test_project_docs.py`.

## Task 7 — Visitor log for the new site; the old one.com files kept

**Started:** 2026-12-15 20:13:20 · **Finished:** 2026-12-15 20:35:30 · **Duration:** 00:22:10

- Tony asked for the old files at one.com to be deleted; shown the 12 items
  (two of them personal 2014 pages still reachable at tony-old. and
  gossip-girl-old.technology-artisans.eu) and told one.com has no bin, he chose
  "Don't delete". Nothing was deleted.
- Tony: "the most complete possible log on the new site … how many visits I
  receive, from where, what browser, mobile/desktop … SQLite". Every page now
  hands Diamond Core a visit slip (`site/static/site.js`, `<body data-visit>`):
  the page, the page that sent the visitor, the browser's language and the
  screen. Diamond Core's front door records it with the address, country,
  network and browser, and its hourly run files it in the SQLite Visitors
  Logbook, table `company_site_visits`, views 16–19 (diamond-core #3026).
- The privacy pages, in the four languages, now say what is recorded about
  each visit, why, and that it is kept 90 days.

Tests: `tests/test_site_build.py` (2 new), `tests/test_site_e2e.py` (1 new: a
page view and a click to the privacy page hand over two slips with the right
details).

## Task 6 — The new site is live

**Started:** 2026-12-15 19:57:54 · **Finished:** 2026-12-15 20:08:06 · **Duration:** 00:10:12

Tony: "merged, let's finish this right away" and "you do ALL the rest".

| Step | Result |
|---|---|
| Diamond Core #3025 deployed | diamondcore.app answered the numbers door at 20:05:15: 40,682 games, 29 countries, 9 languages, 6 disciplines, only to technology-artisans.eu |
| Cloudflare Turnstile | technology-artisans.eu added to the widget "Diamond Core contact" (now 4 hostnames; the other 3 untouched). The box shows "Success!" on the live page |
| Upload | 14 files built from master, uploaded through the one.com File Manager at 20:06; only `index.html` (the holding page) was overwritten. `.htaccess` read first: 2010 FrontPage settings, no redirects |
| Live check | `tests/test_live_site.py`: every page served as built on both addresses; Diamond Core's numbers given to the site |
| Real test message | Sent through the live form at 20:07:04: kept on diamondcore.app marked technology-artisans.eu, no `contact_form_email_failed` alarm |

- `docs/PROJECT_STATUS.md`: live, how to upload a change, the old files still in
  the web space. `docs/NEW_SITE_PLAN.md`: step 5 done.
- Tests: 2 more in `tests/test_project_docs.py`.

## Task 5 — The new site: four languages, live numbers, a contact form through Diamond Core

**Started:** 2026-12-15 18:36:33 · **Finished:** 2026-12-15 19:51:07 · **Duration:** 01:14:34

Tony's choices, all on 2026-12-15: the company behind Diamond Core; English,
Spanish, German, Italian; hosted on one.com (already paid); a contact form,
received by Diamond Core (option A), with Cloudflare's human check (option B);
the pages printed from one text file by a small Python script (option 1); live
numbers ("I want it dynamic"); countries counted where games are played; the
site's messages deleted by Diamond Core after 90 days; Playwright for the
browser tests. And a rule: "do not EVER select a technology without ASKING me
first" — PHP, started without asking, was removed before anything used it.

- `site/content.py`: every word in four languages; the Diamond Core passages
  copied from its brochure. Company name, address and VAT number on every page.
- `site/build.py`: prints `index.html`, `es.html`, `de.html`, `it.html`, four
  privacy pages, `sitemap.xml`; standard library only.
- `site/static/site.js`: first visit opens the browser's language once; the
  numbers are asked of Diamond Core on every visit (the printed ones stay when
  it does not answer); the form is handed to Diamond Core without leaving the
  page and always tells the visitor the outcome, with the address to write to
  when it fails.
- Diamond Core's side is pull request #3025 in diamond-core.
- The holding page and its test are retired: the new site replaces it.

Tests: `tests/test_site_content.py` (7), `tests/test_site_build.py` (17),
`tests/test_site_e2e.py` (9, in Chromium against a stand-in for Diamond Core
on this Mac), `tests/test_live_site.py` (opt-in, after the upload).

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
