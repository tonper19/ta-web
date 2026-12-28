# Project status

_Last updated: 2026-12-28_

## Current state

- The new site is live since 2026-12-15 at https://technology-artisans.eu/
  (and www), served by one.com web hosting with a padlock: four languages (en,
  es, de, it), printed from `site/content.py` by `site/build.py` and uploaded
  through the one.com File Manager. The contact form and the live numbers are
  served by Diamond Core (`/api/technology-artisans/…`, diamond-core #3025).
  The old Django site on DigitalOcean is gone.
- Uploading a change: `python3 site/build.py`, upload the files of `dist/` in
  the one.com File Manager (Hosting settings → File Manager), then
  `LIVE_SITE_CHECK=1 python3 -m unittest tests.test_live_site`.
- The 2020 plain-HTML draft (`index.html`, `about.html`, `services.html`,
  `css/`, `img/`) is still in the repository root; nothing uses it.
- The technical facts the new site must use are recorded in
  `docs/SITE_TECHNICAL_INFO.md`.
- DigitalOcean leaves the project (decided 2026-12-15). The plan, the
  decisions taken and the open ones are in `docs/NEW_SITE_PLAN.md`.
- The site exists for Diamond Core (`/Users/tony/development/diamond-core`).

- The visitor log works since 2026-12-15 (23:21 UTC): every page view is
  filed in Diamond Core's Visitors Logbook, table `company_site_visits`, read
  on the Mac through views 16 to 19 (Desktop shortcut, DB Browser for SQLite).
  The 24 test pings (page `check`) were removed on 2026-12-16 at Tony's
  request; 15 real visits remained.
- The sport is named where a visitor looks first (2026-12-16, Tony): the
  line above the headline, the line under it and "About us" say baseball and
  softball, in all four languages; live since 2026-12-16 16:48 (Lisbon
  time). Diamond Core's footer links back to the site ("A product of
  Technology Artisans SRL"), diamond-core #3033, live since 16:27 UTC.
- The picture beside the headline is Diamond Core's current home page
  (2026-12-28, Tony): the day's games, the main sections and "Being played
  now". Its description was rewritten in all four languages. Uploaded
  (`diamond-core.jpg` and the four pages `index.html`, `es.html`, `de.html`,
  `it.html`); live since 2026-12-28 18:57 (Lisbon time).
- UptimeRobot: "Technology Artisans Website" up; Diamond Core's four checks
  that were falsely red for 54 days are paused (Tony's request).

## Capabilities

| Capability | Since |
|---|---|
| Working rules for Claude in `CLAUDE.md` | 2026-12-15 |
| Task clock: `scripts/task_clock.sh {start,status,stop,line}`, started on every prompt by `.claude/hooks/task_clock.py` | 2026-12-15 |
| Test suite: `python3 -m unittest discover -s tests` | 2026-12-15 |
| Technical facts about domain, email and hosting | 2026-12-15 |
| Five-step plan for the new site | 2026-12-15 |
| Holding page, with `https://`, on both addresses | 2026-12-15 |
| Opt-in live check: `LIVE_SITE_CHECK=1 python3 -m unittest tests.test_live_site` | 2026-12-15 |
| New site: four languages, live numbers, contact form through Diamond Core, Cloudflare human check, privacy pages | 2026-12-15 (live) |
| Browser tests (Playwright) against a stand-in for Diamond Core | 2026-12-15 |
| Outside watch: UptimeRobot checks https://technology-artisans.eu every 5 minutes and e-mails Tony | 2026-12-15 |
| Baseball and softball named at the top of every page and in "About us" | 2026-12-16 |
| Picture beside the headline: Diamond Core's current home page (1400 × 749) | 2026-12-28 |
| Visitor log: every page view hands Diamond Core a visit slip, filed in its SQLite Visitors Logbook (`company_site_visits`, views 16–19; 90 days, no backup) | 2026-12-15 |

## Known limitations

- The visitor log counts only browsers that run the page's script; robots
  reading the pages at one.com are never seen.
- Older files from 2010–2020 are still in the one.com web space next to the
  new site (`about.html`, `services.html`, `index-old.html`, `index-2020.html`,
  `css/`, `img/` and other folders), reachable by direct address.
- German and Italian texts outside the brochure passages, and the privacy
  pages, need a fluent and a legal reader.

- Resolved: one.com hosting is paid and includes the domain; it renews
  automatically every year (current period ends 2027-08-17).
- Resolved: the DigitalOcean server `ubuntu-techart` was destroyed on
  2026-12-15. Its backups remain restorable until about 2027-01-10.
- SPF and DMARC are shown "on" in the one.com panel but are not published.
- Two-step login is not enabled on the one.com account.
- Old files from 2010–2020 are still in the one.com web space, reachable
  by direct address.
- The English-only guard test named in `CLAUDE.md` does not exist yet.
