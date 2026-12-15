#!/usr/bin/env python3
"""Print the technology-artisans.eu pages from site/content.py.

Usage: python3 site/build.py [output folder]   (default: dist/)

Only Python's standard library is used. The output folder is what gets
uploaded to the one.com web space; it is rebuilt from scratch every time.
"""

import shutil
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as C  # noqa: E402

PAGES = {"en": "index.html", "es": "es.html", "de": "de.html", "it": "it.html"}
PRIVACY = {"en": "privacy.html", "es": "privacy-es.html", "de": "privacy-de.html", "it": "privacy-it.html"}
STATIC = ["style.css", "site.js", "logo.png", "diamond-core.jpg", "robots.txt"]


def url(name: str) -> str:
    return f"{C.SITE}/" if name == "index.html" else f"{C.SITE}/{name}"


def e(text: str) -> str:
    return escape(text, quote=True)


def number(value: int, lang: str) -> str:
    """40652 as each language writes it: 40,652 in English, 40.652 in the others."""
    printed = f"{value:,}"
    return printed if lang == "en" else printed.replace(",", ".")


def head(lang: str, title: str, description: str, own: str, alternates: dict) -> str:
    links = "\n".join(
        f'  <link rel="alternate" hreflang="{l}" href="{url(n)}">' for l, n in alternates.items())
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{url(own)}">
{links}
  <link rel="alternate" hreflang="x-default" href="{C.SITE}/">
  <link rel="icon" href="logo.png">
  <link rel="stylesheet" href="style.css">
</head>
"""


def header(lang: str, t: dict, here: dict) -> str:
    switch = "".join(
        f'<a href="{here[l]}" hreflang="{l}" lang="{l}" data-lang="{l}"'
        f'{" aria-current=\"page\"" if l == lang else ""}>{l.upper()}</a>'
        for l in C.LANGUAGES)
    home = PAGES[lang]
    return f"""<header class="top">
  <div class="wrap top-row">
    <a class="brand" href="{home}"><img src="logo.png" alt="Technology Artisans" width="125" height="55"></a>
    <nav class="menu" aria-label="{e(t['nav']['languages'])}">
      <a href="{home}#diamond-core">{e(t['nav']['product'])}</a>
      <a href="{home}#about">{e(t['nav']['about'])}</a>
      <a href="{home}#contact">{e(t['nav']['contact'])}</a>
      <span class="langs" role="group" aria-label="{e(t['nav']['languages'])}">{switch}</span>
    </nav>
  </div>
</header>
"""


def footer(lang: str, t: dict, turnstile_key: str = "") -> str:
    co = C.COMPANY
    return f"""<footer class="foot">
  <div class="wrap foot-row">
    <p><strong>{e(co['name'])}</strong> · {e(co['address'])} · {e(t['footer']['vat'])} {e(co['vat'])}</p>
    <p><a href="mailto:{C.CONTACT_TO}">{C.CONTACT_TO}</a> · <a href="{PRIVACY[lang]}">{e(t['footer']['privacy'])}</a></p>
  </div>
</footer>
<script src="site.js" defer></script>
{f'<script src="{C.TURNSTILE_SCRIPT}" async defer></script>' + chr(10) if turnstile_key else ""}</body>
</html>
"""


def home_page(lang: str, contact_endpoint: str, numbers_endpoint: str, turnstile_key: str,
              visit_endpoint: str) -> str:
    t = C.TEXT[lang]
    h, w, who, n, a, c = t["hero"], t["why"], t["who"], t["nums"], t["about"], t["contact"]
    mail = f'<a href="mailto:{C.CONTACT_TO}">{C.CONTACT_TO}</a>'
    problems = "".join(f"""
      <article class="problem">
        <h3>{e(title)}</h3>
        <p class="today"><span>{e(w['today'])}</span>{e(before)}</p>
        <p class="after"><span>{e(w['with_dc'])}</span>{e(after)}</p>
      </article>""" for title, before, after in w["problems"])
    people = "".join(f"<li><strong>{e(x)}</strong><span>{e(y)}</span></li>" for x, y in who["items"])
    numbers = "".join(
        f'<li><strong data-number="{key}">{number(C.FALLBACK_NUMBERS[key], lang)}</strong>'
        f"<span>{e(label)}</span></li>" for key, label in zip(C.NUMBER_KEYS, n["items"]))
    human = (f'<div class="cf-turnstile" data-sitekey="{turnstile_key}" data-language="{lang}"></div>\n      '
             if turnstile_key else "")
    facts = "".join(f"<li><strong>{e(x)}</strong><span>{e(y)}</span></li>" for x, y in a["facts"])
    consent = e(c["consent"]).replace("{privacy}", f'<a href="{PRIVACY[lang]}">{e(c["privacy_link"])}</a>')
    return (head(lang, t["meta"]["title"], t["meta"]["description"], PAGES[lang], PAGES)
            + f'<body data-visit="{visit_endpoint}">\n' + header(lang, t, PAGES) + f"""<main>
<section class="hero" id="diamond-core">
  <div class="wrap hero-grid">
    <div>
      <p class="kicker">{e(h['kicker'])}</p>
      <h1>{h['h1']}</h1>
      <p class="sub">{e(h['sub'])}</p>
      <p class="actions">
        <a class="button" href="{C.DIAMOND_CORE}">{e(h['cta_dc'])}</a>
        <a class="button ghost" href="#contact">{e(h['cta_contact'])}</a>
      </p>
    </div>
    <figure class="shot"><img src="diamond-core.jpg" alt="{e(h['shot_alt'])}" width="1400" height="695"></figure>
  </div>
</section>

<section class="why">
  <div class="wrap">
    <p class="label">{e(w['label'])}</p>
    <h2>{e(w['h'])}</h2>
    <p class="lead">{e(w['lead'])}</p>
    <div class="problems">{problems}
    </div>
  </div>
</section>

<section class="numbers" id="numbers" data-endpoint="{numbers_endpoint}">
  <div class="wrap">
    <h2>{e(n['h'])}</h2>
    <ul class="stats">{numbers}</ul>
    <p class="note">{e(n['note'])}</p>
  </div>
</section>

<section class="who">
  <div class="wrap">
    <h2>{e(who['h'])}</h2>
    <ul class="people">{people}</ul>
  </div>
</section>

<section class="about" id="about">
  <div class="wrap about-grid">
    <div>
      <p class="label">{e(a['label'])}</p>
      <h2>{e(a['h'])}</h2>
      <p>{e(a['p1'])}</p>
      <p>{e(a['p2'])}</p>
    </div>
    <ul class="facts">{facts}</ul>
  </div>
</section>

<section class="contact" id="contact">
  <div class="wrap narrow">
    <p class="label">{e(c['label'])}</p>
    <h2>{e(c['h'])}</h2>
    <p class="lead">{e(c['lead'])}</p>
    <noscript><p class="notice">{e(c['no_script']).replace('{email}', mail)}</p></noscript>
    <form id="contact-form" data-endpoint="{contact_endpoint}" method="post" novalidate
          data-sending="{e(c['sending'])}">
      <input type="hidden" name="lang" value="{lang}">
      <input type="hidden" name="started" value="">
      <div class="trap" aria-hidden="true">
        <label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label>
      </div>
      <label>{e(c['name'])}<input type="text" name="name" required maxlength="200" autocomplete="name"></label>
      <label>{e(c['organisation'])}<input type="text" name="organisation" maxlength="200" autocomplete="organization"></label>
      <label>{e(c['email'])}<input type="email" name="email" required maxlength="254" autocomplete="email"></label>
      <label>{e(c['message'])}<textarea name="message" required maxlength="5000" rows="6"></textarea></label>
      <label class="check"><input type="checkbox" name="consent" value="yes" required> <span>{consent}</span></label>
      {human}<button class="button" type="submit">{e(c['send'])}</button>
      <p id="form-sent" class="notice ok" role="status" hidden>{e(c['sent'])}</p>
      <p id="form-invalid" class="notice bad" role="alert" hidden>{e(c['invalid'])}</p>
      <p id="form-failed" class="notice bad" role="alert" hidden>{e(c['failed']).replace('{email}', mail)}</p>
    </form>
  </div>
</section>
</main>
""" + footer(lang, t, turnstile_key))


def privacy_page(lang: str, visit_endpoint: str) -> str:
    t = C.TEXT[lang]
    p, co = t["privacy"], C.COMPANY
    to = f'<a href="mailto:{C.CONTACT_TO}">{C.CONTACT_TO}</a>'
    dpa = f'<a href="{C.DPA_URL}">{C.DPA_URL.removeprefix("https://")}</a>'
    sections = "".join(
        f"<h2>{e(title)}</h2><p>"
        + e(body).replace("{address}", e(co["address"])).replace("{vat}", e(co["vat"]))
                 .replace("{to}", to).replace("{dpa}", dpa)
        + "</p>\n" for title, body in p["sections"])
    return (head(lang, f"{p['title']} — {co['name']}", p["title"], PRIVACY[lang], PRIVACY)
            + f'<body data-visit="{visit_endpoint}">\n' + header(lang, t, PRIVACY)
            + f"""<main class="wrap narrow prose">
<h1>{e(p['title'])}</h1>
<p class="note">{e(p['updated'])}</p>
{sections}</main>
""" + footer(lang, t))


def sitemap() -> str:
    urls = "".join(f"  <url><loc>{url(n)}</loc></url>\n" for n in PAGES.values())
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")


def build(out: Path, contact_endpoint: str = C.CONTACT_ENDPOINT,
          numbers_endpoint: str = C.NUMBERS_ENDPOINT, turnstile_key: str = C.TURNSTILE_SITE_KEY,
          visit_endpoint: str = C.VISIT_ENDPOINT) -> None:
    """Print the site into ``out``. The browser tests replace Diamond Core's addresses with a
    stand-in on this Mac and leave the human check out, so they never touch the internet."""
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for lang in C.LANGUAGES:
        (out / PAGES[lang]).write_text(
            home_page(lang, contact_endpoint, numbers_endpoint, turnstile_key, visit_endpoint),
            encoding="utf-8")
        (out / PRIVACY[lang]).write_text(privacy_page(lang, visit_endpoint), encoding="utf-8")
    for name in STATIC:
        shutil.copyfile(HERE / "static" / name, out / name)
    (out / "sitemap.xml").write_text(sitemap(), encoding="utf-8")


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "dist"
    build(target)
    print(f"Built {len(list(target.iterdir()))} files into {target}")
