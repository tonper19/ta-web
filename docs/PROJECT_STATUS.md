# Project status

_Last updated: 2026-12-15_

## Current state

- https://technology-artisans.eu/ shows a holding page (from the retired
  `holding/index.html`) served by one.com web hosting, with a padlock. The old Django site on
  DigitalOcean has been offline since 2026-12-15.
- The new site is built (not uploaded yet): four languages (en, es, de, it),
  printed from `site/content.py` by `site/build.py`. The contact form and the
  live numbers are served by Diamond Core (`/api/technology-artisans/…`).
- The 2020 plain-HTML draft (`index.html`, `about.html`, `services.html`,
  `css/`, `img/`) is still in the repository root; nothing uses it.
- The technical facts the new site must use are recorded in
  `docs/SITE_TECHNICAL_INFO.md`.
- DigitalOcean leaves the project (decided 2026-12-15). The plan, the
  decisions taken and the open ones are in `docs/NEW_SITE_PLAN.md`.
- The site exists for Diamond Core (`/Users/tony/development/diamond-core`).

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
| New site: four languages, live numbers, contact form through Diamond Core, Cloudflare human check, privacy pages | 2026-12-15 (built, not uploaded) |
| Browser tests (Playwright) against a stand-in for Diamond Core | 2026-12-15 |

## Known limitations

- Not live until: the Diamond Core change is merged, technology-artisans.eu is
  added to the Cloudflare human-check widget's hostnames, and the site is uploaded.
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
