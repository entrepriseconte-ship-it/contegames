#!/usr/bin/env python3
"""Game pages: say "free on Android / iPhone" instead of "on iPhone" only (11/12/2026).

Search Console (13/11 -> 11/12/2026): most impressions come from countries
where Android phones are the majority (Korea, Kazakhstan, Myanmar, Laos,
Cambodia, India...), but the game pages written by tools/sortie_appstore.py
still ended their description with "mobile game on iPhone", and the pages of
Le Tailleur de Nuages and Les Rouages Enchantés (on Google Play since
11/12/2026) still said "coming soon to iPhone and Android" outside French
and English.

For every game page in every language except French (already right), the
stores are read from the page's own buttons, and the "free Android / iPhone
game" wording of that language's COCOBOUM! page goes in the eyebrow and, when
the descriptions end with the eyebrow, at the end of the meta / Open Graph /
app card descriptions. Games on Google Play only get "free Android game"
(their App Store button keeps saying "coming soon"); games on the App Store
only are left as they are. Updated 14/12/2026 for the December games.
Idempotent. Run from the repository root after any rebuild of the pages:
    python3 tools/eyebrow_android.py
"""
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from langues import LANGS, page_path  # noqa: E402

# Game folders are found on the disk; the stores are read from each page's own buttons
# (live App Store link, Google Play link). Apps that are not games keep their wording.
SKIP = {"cocoboum", "mieuxchaquejour", "acotedetoi", "factoreo"}
ROOT = Path(__file__).resolve().parents[1]


def game_folders() -> list[str]:
    return sorted(p.parent.name for p in (ROOT / "en").glob("*/index.html")
                  if p.parent.name not in SKIP and 'class="royal-copy"' in p.read_text(encoding="utf-8"))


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


def stores(html: str) -> tuple[bool, bool]:
    block = re.search(r'<div class="royal-copy">.*?</div>', html, re.S).group(0)
    return "apps.apple.com/" in block, "play.google.com/store/apps" in block


def rewrite(code: str, folder: str) -> bool:
    path = page_path(code, folder + "/")
    if not path.exists():
        return False
    html = path.read_text(encoding="utf-8")
    apple, play = stores(html)
    if not play:  # App Store only or not out yet: keep the page wording
        return False
    new = both_text(code) if apple else android_text(code)
    old = EYEBROW.search(html).group(1)
    if old == new or (code == "en" and not apple):  # English Google Play-only pages already say it
        return False
    html, n = re.subn(r'<p class="eyebrow">' + re.escape(old) + "</p>",
                      lambda _m: f'<p class="eyebrow">{new}</p>', html, count=1)
    if n != 1:
        sys.exit(f"{code}/{folder}: eyebrow not found")
    # End of the meta, Open Graph and app card descriptions, when they end with the eyebrow
    # (pages that have a description of their own only change their eyebrow).
    ending = re.compile(re.escape(old) + r'(?=[^\w\s"<]?")')
    if len(ending.findall(html)) >= 3:
        html = ending.sub(lambda _m: new, html)
    path.write_text(html, encoding="utf-8")
    return True


def main() -> None:
    changed = 0
    folders = game_folders()
    for code in codes():
        if code == "fr":
            continue
        for folder in folders:
            changed += rewrite(code, folder)
    print(f"{changed} game pages updated ({len(folders)} games)")


if __name__ == "__main__":
    main()
