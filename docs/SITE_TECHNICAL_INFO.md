# Technical information for the new site

Facts gathered on 2026-12-15 from the public internet (name records,
registry, the live server's answers) and from Tony's GitHub account.
Nothing was logged into; nothing was changed anywhere.

The current site will be removed completely. This file keeps only what the
**new** site must know about the domain, the email and the hosting.

## 1. Who does what — the short version

| Job | Who does it today | Notes |
|---|---|---|
| Domain owner record (registrar) | **One.com A/S** | `.eu` registry is EURid; registrant details are private |
| Name records (DNS) | **One.com** (`ns01.one.com`, `ns02.one.com`) | Changed in the one.com control panel |
| Email for `@technology-artisans.eu` | **One.com** mail servers (Copenhagen) | Must keep working when the site changes |
| The web site itself | **DigitalOcean** server — **not one.com** | IPv4 `64.225.75.149`, IPv6 `2a03:b0c0:2:f0::2d0:3001` |
| Visitor statistics | Clicky (site id `101255373`) | Old site only |

So "hosted by one.com" is only half true: one.com holds the domain, the
name records and the email; the pages are served from a DigitalOcean
server that Tony rents separately.

## 2. Domain

| Item | Value |
|---|---|
| Domain | `technology-artisans.eu` (and `www.technology-artisans.eu`) |
| Registrar | One.com A/S — https://www.one.com |
| Technical contact | One.com A/S, `hostmaster@one.com` |
| Registry | EURid (`.eu`) |
| DNSSEC (tamper protection on name records) | **On** — ECDSA P-256 key, DS key tag 9025 |
| Record serial seen | `2026120901` — the zone was last changed on or around 2026-12-09 |

## 3. Name records (DNS) as of 2026-12-15

| Name | Type | Value |
|---|---|---|
| `technology-artisans.eu` | A | `64.225.75.149` (DigitalOcean) |
| `technology-artisans.eu` | AAAA | `2a03:b0c0:2:f0::2d0:3001` (DigitalOcean) |
| `www.technology-artisans.eu` | A | `64.225.75.149` |
| `technology-artisans.eu` | NS | `ns01.one.com`, `ns02.one.com` |
| `technology-artisans.eu` | MX (priority 10) | `mx1.pub.mailpod6-cph3.one.com` |
| `technology-artisans.eu` | MX (priority 10) | `mx2.pub.mailpod6-cph3.one.com` |
| `technology-artisans.eu` | MX (priority 10) | `mx3.pub.mailpod6-cph3.one.com` |
| `technology-artisans.eu` | TXT | **none** |
| `_dmarc.technology-artisans.eu` | TXT | **none** |
| `technology-artisans.eu` | CAA | none |

**Rule for the new site:** only the `A`, `AAAA` and `www` records may move
to the new host. The three `MX` records must stay exactly as they are, or
email stops arriving.

## 4. Email

- Known address: `info@technology-artisans.eu` (shown on the old site).
- Mail is received by one.com (`mailpod6`, Copenhagen data centre).
- **No SPF and no DMARC records exist.** These are the public notes that
  tell other mail servers "mail from this domain really comes from one.com".
  Without them, mail sent from `info@` is more likely to land in spam, and
  anybody can pretend to send mail as the company.
- To fix before the new site sends any email (for example a contact form):
  add the SPF and DMARC records one.com recommends in its help pages
  (one.com publishes the exact SPF text; it is an `include:` of one.com's
  own list). Check one.com's DKIM (email signature) setting at the same time.

## 5. The current web server (to be switched off)

| Item | Value |
|---|---|
| Provider | DigitalOcean, LLC |
| Address | `64.225.75.149` / `2a03:b0c0:2:f0::2d0:3001` |
| Web server | nginx 1.14.0 on Ubuntu (the version shipped with Ubuntu 18.04, out of standard support since 2023) |
| Secure address (`https://`) | **Not available** — port 443 closed, no certificate |
| Open doors (ports) | 22 (remote login, SSH) and 80 (plain web) |
| Application | Django 3.0.6 (out of support since 2021), PostgreSQL, gunicorn |
| Source code | GitHub `tonper19/techart_web_project` (public), last change 2020-05-31 |
| Admin page | `/admin/` is reachable from the whole internet |

The code in **this** repository (`ta-web`, three plain HTML pages from
2020) is an older draft. It is **not** what the live site runs.

### Before the old server is switched off

1. **Contact-form messages.** The old site stored every "Get in touch"
   message in its database (name, company, email, phone, message, and the
   visitor's IP address). They were never emailed to anyone — they could
   only be read on `/admin/`. Export them first if they matter.
2. **DigitalOcean account.** Destroying the server stops its monthly bill.
   Check the account for backups or snapshots, which are billed separately.
3. **Public repository.** `tonper19/techart_web_project` contains a secret
   key and a database password in its history. They are probably the
   development ones (production settings were kept off GitHub), but the
   repository should be made private or archived once the server is gone.
4. **Clicky.** Cancel the Clicky statistics account if it is still paid.

## 6. What the new site must provide

| Need | Why |
|---|---|
| A secure address (`https://`) with an automatic certificate | Browsers mark plain `http://` sites as "Not secure" |
| Both `technology-artisans.eu` and `www.` answering, one sending to the other | Both are in use today |
| The company name **Technology Artisans SRL** | The old pages still say SPRL |
| A privacy notice if any visitor data is collected | The old contact form stored IP addresses without one |
| Contact form messages that reach Tony loudly (email), not a silent table | "Nothing fails silently" rule |
| MX records untouched | Email must keep working |

## 7. Still unknown — only Tony can find these

| Question | Where to look |
|---|---|
| Does Tony also pay one.com for **web hosting** (not only domain + email)? | one.com control panel → products / invoices |
| Domain renewal date and auto-renew | one.com control panel → domain |
| Which mailboxes exist besides `info@` | one.com control panel → email |
| DigitalOcean monthly cost, region, backups | DigitalOcean control panel → Droplets / Billing |
| Is there anything of value on the old server besides the contact messages? | DigitalOcean server |
| Company number (BCE/KBO) and legal address, for the site's legal notice | Company records |

## 8. How these facts were gathered (to check them again)

```
dig +short A|AAAA|MX|NS|TXT|SOA|CAA technology-artisans.eu
dig +short TXT _dmarc.technology-artisans.eu
whois technology-artisans.eu            # registrar, DNSSEC key
whois 64.225.75.149                     # owner of the server address
curl -sI http://technology-artisans.eu/ # server software
curl -sI https://technology-artisans.eu/  # fails: no secure address
```
