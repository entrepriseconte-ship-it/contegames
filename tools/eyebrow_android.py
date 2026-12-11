#!/usr/bin/env python3
"""Game pages: say "free on Android / iPhone" instead of "on iPhone" only (11/12/2026).

Search Console (13/11 -> 11/12/2026): most impressions come from countries
where Android phones are the majority (Korea, Kazakhstan, Myanmar, Laos,
Cambodia, India...), but the game pages written by tools/sortie_appstore.py
still ended their description with "mobile game on iPhone", and the pages of
Le Tailleur de Nuages and Les Rouages Enchantés (on Google Play since
11/12/2026) still said "coming soon to iPhone and Android" outside French
and English.

For every language except French (already right), this script takes the
"free Android / iPhone game" wording of that language's COCOBOUM! page and:
- for the games out on both stores: puts it in place of the old eyebrow, in
  the visible eyebrow and at the end of the meta / Open Graph / app card
  descriptions;
- for Les Tableaux Ensorcelés and Royaume des Mots Croisés (descriptions of
  their own): only in the visible eyebrow;
- for the games on Google Play only: the same wording without iPhone
  ("free Android game"); their App Store button keeps saying "coming soon".
Idempotent. Run from the repository root after any rebuild of the pages:
    python3 tools/eyebrow_android.py
"""
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from langues import LANGS, page_path  # noqa: E402

BOTH = ["sauvequifleche", "royaumedesenigmes", "caligulavsgladiators", "gnomedescavernes",
        "royaumedesrunes", "serpentdesrunes", "chateaudeslumieres", "petitdragon", "bastionboule"]
EYEBROW_ONLY = ["tableauxensorceles", "royaumedesmotscroises"]
ANDROID_ONLY = ["tailleurdenuages", "rouagesenchantes"]  # English pages already say it

# Languages whose COCOBOUM! eyebrow does not have the plain "Android / iPhone" wording.
BOTH_TEXT = {"he": "משחק חינמי לאנדרואיד ולאייפון", "bho": "Android / iPhone के फ्री गेम",
             "mai": "Android / iPhone क फ्री गेम"}
ANDROID_TEXT = {"he": "משחק חינמי לאנדרואיד", "bho": "Android के फ्री गेम", "mai": "Android क फ्री गेम",
                "eu": "Androiderako doako jokoa", "fo": "Ókeypis Android-spæl"}

EYEBROW = re.compile(r'<p class="eyebrow">([^<]*)</p>')


def codes() -> list[str]:
    return [lang if isinstance(lang, str) else lang[0] for lang in LANGS]


def both_text(code: str) -> str:
    if code in BOTH_TEXT:
        return BOTH_TEXT[code]
    text = EYEBROW.search(page_path(code, "cocoboum/").read_text(encoding="utf-8")).group(1)
    if "Android / iPhone" not in text and "Android- / iPhone" not in text:
        sys.exit(f"{code}: unexpected COCOBOUM! eyebrow {text!r}")
    return text


def android_text(code: str) -> str:
    return ANDROID_TEXT.get(code) or both_text(code).replace("Android / iPhone", "Android")


def rewrite(code: str, folder: str, new: str, descriptions: bool) -> bool:
    path = page_path(code, folder + "/")
    html = path.read_text(encoding="utf-8")
    old = EYEBROW.search(html).group(1)
    if old == new:
        return False
    html, n = re.subn(r'<p class="eyebrow">' + re.escape(old) + "</p>",
                      lambda _m: f'<p class="eyebrow">{new}</p>', html, count=1)
    if n != 1:
        sys.exit(f"{code}/{folder}: eyebrow not found")
    if descriptions:
        # End of the meta, Open Graph and app card descriptions: old text right before
        # an optional full stop and the closing quote.
        html, n = re.subn(re.escape(old) + r'(?=[^\w\s"<]?")', lambda _m: new, html)
        if n < 3:
            sys.exit(f"{code}/{folder}: only {n} description endings found for {old!r}")
    path.write_text(html, encoding="utf-8")
    return True


def main() -> None:
    changed = 0
    for code in codes():
        if code == "fr":
            continue
        for folder in BOTH:
            changed += rewrite(code, folder, both_text(code), True)
        for folder in EYEBROW_ONLY:
            changed += rewrite(code, folder, both_text(code), False)
        if code != "en":
            for folder in ANDROID_ONLY:
                changed += rewrite(code, folder, android_text(code), True)
    print(f"{changed} game pages updated")


if __name__ == "__main__":
    main()
