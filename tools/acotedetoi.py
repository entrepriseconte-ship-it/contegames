#!/usr/bin/env python3
"""Add the À Côté de Toi frame (free travel guide to France, App Store id6837904130) to every home page.

Same golden frame as the games, placed right after the Factoreo frame (tools/factoreo.py).
The icon and the gold button both open the App Store page (visitor's own storefront).
Texts: tools/acotedetoi_textes.txt (code|eyebrow|card text). Idempotent.
Run from the repository root, after tools/factoreo.py: python3 tools/acotedetoi.py
"""
from html import escape
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import langues  # noqa: E402
from factoreo import FRAME  # noqa: E402
import google_play  # noqa: E402

NAME = "À Côté de Toi"
APP_ID = "6837904130"  # public on the App Store (checked 03/12/2026)
PACKAGE = "com.contegames.acotedetoi"  # public on Google Play (checked 11/12/2026)
TEXTS = {}
for line in (ROOT / "tools/acotedetoi_textes.txt").read_text(encoding="utf-8").splitlines():
    if line.strip():
        code, ey, card = line.split("|")
        TEXTS[code] = (ey, card)


def home(code: str) -> None:
    path = ROOT / ("index.html" if code == "fr" else f"{code}/index.html")
    html = path.read_text(encoding="utf-8")
    html = re.sub(r"<!--acotedetoi-->.*?<!--/acotedetoi-->", "", html, flags=re.S)
    assets = re.search(r'<img src="([^"]*)royaume-icone\.jpg"', html).group(1)
    # App Store button copied from the page's own Caligula card (local label, visitor's store)
    btn = re.search(r'<a class="button button-store button-appstore" href="https://apps\.apple\.com/app/id6822433598[^"]*" aria-label="Caligula vs Gladiators - App Store">.*?</a>', html, re.S).group(0)
    btn = btn.replace("id6822433598", "id" + APP_ID).replace("Caligula vs Gladiators - App Store", f"{NAME} - App Store")
    link = re.search(r'href="([^"]*)"', btn).group(1)
    ey, text = (escape(t, quote=True) for t in TEXTS[code])
    card = (f'<!--acotedetoi--><article class="project-card nature-panel framed-panel acotedetoi-card">{FRAME}'
            f'<div class="project-content"><p class="eyebrow">{ey}</p><h3>{NAME}</h3>'
            f'<a class="project-thumb" href="{link}" target="_blank" rel="noopener"><img src="{assets}acotedetoi-icone.jpg" alt="{NAME}" loading="lazy" width="540" height="540" /></a>'
            f'<p>{text}</p><div class="project-links">{btn}{google_play.play_button(PACKAGE, NAME, "site-accueil")}</div></div></article><!--/acotedetoi-->')
    end = "<!--/factoreo-->"
    if html.count(end) != 1:
        raise SystemExit(f"{path}: no Factoreo frame")
    html = html.replace(end, end + card, 1)
    from accueil_grimoire import save_home
    save_home(path, html, code)


if __name__ == "__main__":
    codes = [c for c, _h, _n in langues.LANGS]
    missing = [c for c in codes if c not in TEXTS]
    if missing:
        raise SystemExit(f"missing texts: {missing}")
    for c in codes:
        home(c)
    print(f"{len(codes)} home pages")
