# Technical information for the new site

First gathered on 2026-12-15 from the public internet (name records,
registry, server answers); completed the same day from Tony's one.com
control panel, with him logged in.

This repository is **public**. Mailbox names, prices and payment details
are deliberately not written here; they are in the one.com panel.

## 1. Who does what

| Job | Who | Notes |
|---|---|---|
| Domain (registrar) | **One.com A/S** | `.eu` registry is EURid |
| Name records (DNS) | **One.com** (`ns01.one.com`, `ns02.one.com`) | Changed in the one.com panel → Domain → DNS settings |
| Email for `@technology-artisans.eu` | **One.com** mail servers (Copenhagen) | Must keep working through every change |
| The web site | **One.com web hosting** since 2026-12-15 | Holding page from `holding/index.html` |
| ~~The old 2020 Django site~~ | ~~DigitalOcean~~ | Offline since 2026-12-15; server destroyed the same day |

## 2. The one.com account

| Item | Value |
|---|---|
| Plan | "Beginner" web hosting, billed yearly; the domain is included in the plan |
| Current period | 2026-08-18 → 2027-08-17 |
| Renewal | Automatic: invoice in June, paid by the card on file in July. Paid this way every year since at least 2022 |
| Web space | 50 GB (about 2 GB used, mostly email) |
| Free padlock (`https://`) | Yes — automatic certificate for `*.technology-artisans.eu` |
| Mailboxes | Unlimited allowed; 7 in use, plus 4 forwarding addresses |
| Also billed by one.com | A monthly Microsoft Office 365 Plus subscription |
| Two-step login (2FA) | **Not enabled** |

## 3. Name records (DNS) as of 2026-12-15, after the change

| Name | Type | Value |
|---|---|---|
| `technology-artisans.eu` and `www` | A | `46.30.215.134` (one.com web hosting) |
| `technology-artisans.eu` and `www` | AAAA | `2a02:2350:5:106:31:cefd:e8b9:516a` (one.com) |
| `technology-artisans.eu` | NS | `ns01.one.com`, `ns02.one.com` |
| `technology-artisans.eu` | MX (priority 10) | `mx1.pub.mailpod6-cph3.one.com`, `mx2…`, `mx3…` |
| `rsa1`, `rsa2`, `ed1`, `ed2` `._domainkey` | CNAME | one.com email signatures (DKIM) — **published** |
| `ftp` | CNAME | `ftp.cmlwzohff.service.one` |
| `tony-old`, `gossip-girl-old` | A / AAAA | one.com web hosting (old sub-sites) |
| `technology-artisans.eu` | TXT (SPF) | **shown "on" in the panel, but not published** |
| `_dmarc` | TXT | **shown "on" in the panel, but not published** |

Removed on 2026-12-15, with Tony's approval: the four records that sent
`technology-artisans.eu` and `www` to DigitalOcean (`64.225.75.149` and
`2a03:b0c0:2:f0::2d0:3001`). They can be recreated in the panel if ever
needed.

**Rule for the new site:** only the `A`, `AAAA` and `www` records may move
to a new home. The three `MX` records must stay exactly as they are, or
email stops arriving.

**Keep the address book at one.com.** Its Nameservers page warns that
moving the name records to another company switches off one.com's web
hosting **and its email**.

## 4. Email

- Mail is received by one.com (`mailpod6`, Copenhagen).
- Mail programs: IMAP `imap.one.com:993`, POP3 `pop.one.com:995`,
  SMTP `send.one.com:465`.
- Email signatures (DKIM): published.
- **SPF and DMARC: not published**, although the panel shows them switched
  on. Without them, mail from the domain is more likely to land in spam,
  and anyone can pretend to send mail as the company. This is a question
  for one.com support (24/7 chat in the panel).
- One mailbox is two-thirds full (3 GB limit each).

## 5. The web space at one.com

- Reached through panel → Hosting settings → File Manager (or SFTP).
- `index.html` is the holding page; the 2020 draft was renamed
  `index-2020.html`, not deleted.
- Older material is still there: folders and pages from 2010–2020
  (`about.html`, `services.html`, `index-old.html`, `css`, `img`,
  `images-old`, `annabelle-old`, `gossip-girl-old`, `tony-old`, `.ilosoft`,
  `.htaccess`). They are reachable by anyone who knows their address.

## 6. The old DigitalOcean server — destroyed on 2026-12-15

| Item | Value |
|---|---|
| Name | `ubuntu-techart` (project "Technology Artisans Web", Amsterdam AMS3) |
| Address | `64.225.75.149` / `2a03:b0c0:2:f0::2d0:3001` — no longer answers |
| Software | nginx 1.14 on Ubuntu 18.04, Django 3.0.6, PostgreSQL |
| Cost while it ran | $6.00 a month + weekly backups |
| Source code | GitHub `tonper19/techart_web_project` (public) |

Checked before deleting: only remote login (22) and plain web (80) were
open; it served only technology-artisans.eu; no extra disks, no snapshots;
nothing in Tony's other projects pointed to it. Its files could not be
inspected (no login key on this Mac). Tony chose to delete without a copy.

DigitalOcean keeps the server's 4 weekly backups until their own deletion
dates; the last one disappears around 2027-01-10. Until then the server
could still be restored from the DigitalOcean panel → Backups & Snapshots.

The same DigitalOcean account holds other work, **not part of this
project** and not touched: servers `metabase.sabr` (London) and `ubuntu1`
(Amsterdam), and one managed database, in the projects "eu.sabr.ballgame"
and "carretera". The project "Technology Artisans Web" is now empty.

Still to do: make `tonper19/techart_web_project` private or archive it
(it contains a database password), and cancel Clicky if still paid.

## 7. What the new site must provide

| Need | Why |
|---|---|
| `https://` on both addresses | one.com already provides it for free |
| The company name **Technology Artisans SRL** | Not SPRL any more |
| A privacy notice if any visitor data is collected | Belgian/EU law |
| Contact messages that reach Tony loudly (email) | "Nothing fails silently" rule |
| MX records untouched | Email must keep working |

## 8. How these facts were gathered (to check them again)

Run each question separately — in this Mac's shell, a question stored in a
variable is not split into words, and every answer comes back empty.

```
dig +short A technology-artisans.eu @ns01.one.com
dig +short MX technology-artisans.eu @ns01.one.com
dig +short TXT technology-artisans.eu @ns01.one.com
dig +short TXT _dmarc.technology-artisans.eu @ns01.one.com
dig +short CNAME rsa1._domainkey.technology-artisans.eu @ns01.one.com
whois technology-artisans.eu
LIVE_SITE_CHECK=1 python3 -m unittest tests.test_live_site
```

## 9. Watching from outside

Tony, 2026-12-15: *"I would like to have a warning if the site is down."*

| Item | Value |
|---|---|
| Service | UptimeRobot, the same account that watches Diamond Core |
| Check | "Technology Artisans Website": https://technology-artisans.eu answers, every 5 minutes |
| Who is warned | E-mail to Tony's Gmail |
| Since | 2026-12-15, first result "Up" |

The visitor log: every page hands Diamond Core a visit slip; read it in
Diamond Core's Visitors Logbook (Desktop shortcut, DB Browser for SQLite),
views 16 to 19 and table `company_site_visits`.
