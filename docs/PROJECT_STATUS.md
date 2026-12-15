# Project status

_Last updated: 2026-12-15_

## Current state

- https://technology-artisans.eu/ shows a holding page (`holding/index.html`)
  served by one.com web hosting, with a padlock. The old Django site on
  DigitalOcean has been offline since 2026-12-15.
- This repository holds an older plain-HTML draft (three pages, 2020).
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

## Known limitations

- Resolved: one.com hosting is paid and includes the domain; it renews
  automatically every year (current period ends 2027-08-17).
- Resolved: the DigitalOcean server `ubuntu-techart` was destroyed on
  2026-12-15. Its backups remain restorable until about 2027-01-10.
- SPF and DMARC are shown "on" in the one.com panel but are not published.
- Two-step login is not enabled on the one.com account.
- Old files from 2010–2020 are still in the one.com web space, reachable
  by direct address.
- The English-only guard test named in `CLAUDE.md` does not exist yet.
