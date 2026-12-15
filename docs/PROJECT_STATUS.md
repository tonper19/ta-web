# Project status

_Last updated: 2026-12-15_

## Current state

- The live site at http://technology-artisans.eu/ runs an old Django
  application (2020) on a DigitalOcean server, **not** the code in this
  repository. It will be removed completely and rebuilt.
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

## Known limitations

- Unknown: whether one.com web hosting is paid, the domain renewal date,
  automatic renewal, and the list of mailboxes.

- No secure address (`https://`) on the live site.
- No SPF or DMARC email records for the domain.
- The live server runs software that is out of support (Ubuntu 18.04
  era nginx, Django 3.0).
- No end-to-end (browser) tests yet: there is no new site to test.
- The English-only guard test named in `CLAUDE.md` does not exist yet.
