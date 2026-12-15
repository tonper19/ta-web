# Plan for the new Technology Artisans site

_Written 2026-12-15. Decisions are recorded here as Tony makes them._

## Why the site exists

Technology Artisans SRL is the company behind **Diamond Core**
(`/Users/tony/development/diamond-core`, live at https://diamondcore.app).
The new site presents the company and Diamond Core.

## Decisions taken

| Date | Decision |
|---|---|
| 2026-12-15 | The current site is removed completely; nothing of it is reused. |
| 2026-12-15 | DigitalOcean leaves the project. New provider: "maybe Hetzner, like Diamond Core". |
| 2026-12-15 | The old site goes offline now (Tony: nobody looks at it). Done: the 4 DigitalOcean name records were deleted at one.com. |
| 2026-12-15 | Until the new site exists, a simple holding page (`holding/index.html`) is shown, served by one.com web hosting. |

| 2026-12-15 | Site content: the company behind Diamond Core (Tony's choice). |
| 2026-12-15 | Languages: English, Spanish, German, Italian. |
| 2026-12-15 | Hosting: one.com web hosting, already paid. |
| 2026-12-15 | Contact form (not just an email link). No PHP, ever (Tony: "do not EVER select a technology without ASKING me first"). |
| 2026-12-15 | The form's message is received by Diamond Core itself (option A); the visitor stays on technology-artisans.eu. |
| 2026-12-15 | The pages are printed from one text file by a small Python script, standard library only (option 1). |
| 2026-12-15 | The numbers are live, asked of Diamond Core on every visit; countries are where games are played. |
| 2026-12-15 | Diamond Core keeps each message 90 days, then deletes it; only this site's messages (Diamond Core's own are kept). |
| 2026-12-15 | Spam protection: traps plus Cloudflare's human check (option B). |
| 2026-12-15 | The new kind of e-mail from Diamond Core is agreed (Tony: "I do agree"). |
| 2026-12-15 | Browser tests with Playwright, the tool Diamond Core uses. |
| 2026-12-15 | The old 2010–2020 files in the one.com web space are kept (Tony: "Don't delete"). |
| 2026-12-15 | Visitor log: every page view hands Diamond Core a visit slip, kept in its SQLite Visitors Logbook, 90 days, no backup; the privacy pages say so. |

## Decisions still open

| # | Question | Options |
|---|---|---|
| D1 | Where the pages live | (a) own small Hetzner server; (b) on Diamond Core's Hetzner server; (c) Cloudflare Pages, no server at all; (d) one.com web hosting, already paid, padlock included |
| D2 | Who keeps the address book (DNS) | keep one.com (recommended: moving it switches off one.com email), or move to Cloudflare like diamondcore.app |
| D3 | What the site says | pages, languages, how much about Diamond Core |

Notes for D1:

- (a) separate, about €4–6 a month, but the server needs updating for
  years. The DigitalOcean server was never updated after 2020; that is the
  risk this option carries.
- (b) no extra cost, but the company site would share the machine that
  runs Diamond Core's live service. A mistake on the company site could
  touch diamondcore.app. Not recommended.
- (c) free, padlock automatic, nothing to update, same company as
  Diamond Core's address book. A contact form needs a small extra piece.
- (d) found on 2026-12-15: the one.com plan Tony already pays for includes
  web hosting with an automatic padlock. No extra cost, nothing to update.
  It serves plain pages; a contact form needs a small extra piece here too.

## Step 1 — Know what we own (one.com account) — DONE 2026-12-15

Findings: `docs/SITE_TECHNICAL_INFO.md`, section 2. Left open: two-step
login is off; SPF and DMARC are not published; what Office 365 is used for.

Tony logs in to one.com; Claude can walk through it with him.

- Which products are paid: domain, email, **web hosting**?
- Domain renewal date; switch automatic renewal **on**.
- List of mailboxes besides `info@`.
- What the web hosting is used for, if it exists (nothing points to it).

## Step 2 — Decide the new home (D1, D2)

Nothing changes on the internet in this step.

## Step 3 — Protect the email

- Add the SPF and DMARC notes one.com recommends.
- The three MX records stay exactly as they are through every step.
- Test: send a mail from `info@` to an outside mailbox and read its
  headers; SPF must say "pass".

## Step 4 — Build and test the new site

- Built in this repository, test first, with browser (end-to-end) tests.
- Shown at a temporary address before anything is switched.

## Step 5 — Switch over, then switch off — DONE 2026-12-15

Live at 20:06 WET: Diamond Core #3025 deployed (20:05), technology-artisans.eu
added to the Cloudflare Turnstile widget "Diamond Core contact", 14 files
uploaded to one.com, live check green, a test message received by Diamond Core
and e-mailed with no alarm.

1. Point `technology-artisans.eu` and `www` to the new home. MX untouched.
2. Check the padlock, both addresses, and that email still arrives.
3. ~~Export the old contact-form messages~~ — not wanted (Tony, 2026-12-15).
4. DONE 2026-12-15: DigitalOcean server `ubuntu-techart` destroyed. The
   account stays open: it holds other projects.
5. ~~Cancel one.com web hosting if unused~~ — it is used: it serves the
   holding page, and it includes the domain.
6. Make `tonper19/techart_web_project` private or archive it.
7. Cancel Clicky if it is still paid.
