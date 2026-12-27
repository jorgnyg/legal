#!/usr/bin/env python3
"""Bygger den offentlige legal-siden for alle appene fra markdown.

Ett offentlig repo, én mappe per app: `legal/claimpack/`, `legal/exifkit/` og så videre. Hver mappe
får en `index.html` med personvern og support på norsk og engelsk, og roten får en forside som lister
opp appene. Da er det én URL å forholde seg til i App Store Connect per app, og ett sted å rette tekst.

    ./bygg.py            # skriver index.html i hver appmappe og i roten
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent
APPER = [
    {"mappe": "claimpack", "navn": "ClaimPack", "undertittel": "Innbo og skadesak / home inventory"},
    {"mappe": "exifkit", "navn": "ExifKit", "undertittel": "Bildemetadata / photo metadata"},
    {"mappe": "lighthike", "navn": "LightHike", "undertittel": "Pakkeliste / packing weight",
     "ferdig": True},
    {"mappe": "co-parenting-record", "navn": "Co-Parenting Record",
     "undertittel": "Samforeldrejournal / co-parenting record"},
    {"mappe": "foil-ledger", "navn": "Foil Ledger", "undertittel": "Kortsamling og priser / card collection and prices"},
]

SKALL = """<!doctype html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="only light">
<title>{tittel}</title>
<style>
  /* Fast lyst tema. Siden er en juridisk side, ikke en app: når den følger systemets mørke modus,
     blir den i noen nettlesere invertert til lys tekst på lys bakgrunn. Her står fargene fast. */
  :root {{ color-scheme: only light; }}
  html {{ background: #F4F6F9; }}
  body {{ margin: 0 auto; max-width: 720px; padding: 40px 22px 96px;
          background: #F4F6F9; color: #0D1526;
          font: 16px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, sans-serif; }}
  h1 {{ font-size: 30px; line-height: 1.2; margin: 0 0 6px; letter-spacing: -0.4px; color: #0D1526; }}
  h2 {{ font-size: 20px; margin: 36px 0 10px; color: #0D1526; }}
  h3 {{ font-size: 16px; margin: 22px 0 6px; color: #0D1526; }}
  p, li {{ margin: 0 0 12px; color: #1B2433; }}
  ul {{ padding-left: 22px; }}
  a {{ color: #14479E; }}
  a:visited {{ color: #4A3C9E; }}
  .dempet {{ color: #55637A; font-size: 14px; }}
  .kort {{ background: #FFFFFF; border: 1px solid #E2E8F1; border-radius: 16px;
           padding: 20px 22px; margin: 22px 0 30px; }}
  nav {{ display: flex; gap: 14px; flex-wrap: wrap; margin: 18px 0 0; font-size: 14px; }}
  hr {{ border: 0; border-top: 1px solid rgba(120,140,170,.25); margin: 40px 0; }}
</style>
</head>
<body>
{tittelblokk}
{innhold}
<p class="dempet">{bunntekst}</p>
</body>
</html>
"""


def inline(tekst: str) -> str:
    tekst = html.escape(tekst)
    tekst = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", tekst)
    tekst = re.sub(r"`(.+?)`", r"<code>\1</code>", tekst)
    tekst = re.sub(r"\[(.+?)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', tekst)
    return tekst


def til_html(markdown: str, hopp_over_h1: bool = True) -> str:
    linjer = markdown.splitlines()
    ut: list[str] = []
    i = 0
    while i < len(linjer):
        linje = linjer[i].rstrip()
        if not linje:
            i += 1
            continue
        if linje.startswith("# ") and hopp_over_h1:
            i += 1
            continue
        if linje.startswith("## "):
            ut.append(f"<h3>{html.escape(linje[3:])}</h3>")
            i += 1
            continue
        if linje.startswith("- "):
            ut.append("<ul>")
            while i < len(linjer) and linjer[i].startswith("- "):
                ut.append(f"<li>{inline(linjer[i][2:])}</li>")
                i += 1
            ut.append("</ul>")
            continue
        avsnitt = [linje]
        i += 1
        while i < len(linjer) and linjer[i].strip() and not linjer[i].startswith(("- ", "#")):
            avsnitt.append(linjer[i].rstrip())
            i += 1
        ut.append(f"<p>{inline(' '.join(avsnitt))}</p>")
    return "\n".join(ut)


def les(mappe: Path, navn: str) -> str:
    fil = mappe / navn
    return fil.read_text() if fil.exists() else ""


def bygg_app(app: dict) -> None:
    mappe = ROT / app["mappe"]
    if app.get("ferdig"):
        print(f"{app['navn']}: ferdig side, hoppet over")
        return

    norsk_p = til_html(les(mappe, "privacy.md"))
    norsk_s = til_html(les(mappe, "support.md"))
    eng_p = til_html(les(mappe, "privacy.en.md"))
    eng_s = til_html(les(mappe, "support.en.md"))

    innhold = f"""<div class="kort">
<h2 id="personvern">Personvernerklæring</h2>
{norsk_p}
<h2 id="support">Support</h2>
{norsk_s}
</div>
<hr>
<div class="kort">
<h2 id="privacy">Privacy policy</h2>
{eng_p}
<h2 id="support-en">Support</h2>
{eng_s}
</div>"""

    tittelblokk = f"""<h1>{html.escape(app['navn'])}</h1>
<p class="dempet">Personvern og support · Privacy and support</p>
<nav><a href="#personvern">Personvern</a><a href="#support">Support</a>
<a href="#privacy">Privacy</a><a href="#support-en">Support (English)</a></nav>"""

    side = SKALL.format(tittel=f"{app['navn']} — personvern og support", tittelblokk=tittelblokk,
                        innhold=innhold,
                        bunntekst=f"{html.escape(app['navn'])} · Jørgen Nygaard · "
                                  f'<a href="mailto:hello@newfarm.dev">hello@newfarm.dev</a>')
    (mappe / "index.html").write_text(side)
    print(f"{app['navn']}: skrev {mappe / 'index.html'} ({len(side)} tegn)")


def bygg_rot() -> None:
    rader = "\n".join(
        f'<li><a href="{a["mappe"]}/">{html.escape(a["navn"])}</a> — {html.escape(a["undertittel"])}</li>'
        for a in APPER
    )
    side = SKALL.format(
        tittel="Personvern og support",
        tittelblokk="<h1>Personvern og support</h1>"
                   '<p class="dempet">Juridiske sider for appene til Jørgen Nygaard.</p>',
        innhold=f'<div class="kort"><ul>{rader}</ul></div>',
        bunntekst='Jørgen Nygaard · <a href="mailto:hello@newfarm.dev">hello@newfarm.dev</a>',
    )
    (ROT / "index.html").write_text(side)
    print(f"rot: skrev {ROT / 'index.html'}")


if __name__ == "__main__":
    for app in APPER:
        bygg_app(app)
    bygg_rot()
