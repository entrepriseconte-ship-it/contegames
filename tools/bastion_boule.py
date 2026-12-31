#!/usr/bin/env python3
"""Add Bastion Boule (App Store id6839379815, public since 30/11/2026) to the site, in every language.

Same layout as the 7 games of 13/11/2026 (tools/jeux_novembre.py, key "b"):
- texts: French/English in tools/jeux_novembre_textes.py; every other language in
  tools/bastion_textes.txt (code|card|genre|tag|desc|h2|p1|p2|f1|f2|f3|...), merged into
  tools/langues_jeux/<code>.json as "b.<field>";
- the page /bastionboule/ is built in every language, its card is added at the end of the
  game cards of the home page (before <!--/jeux-novembre-->), then the sitemap and the
  hreflang links are updated and tools/sortie_appstore.py puts the real App Store button.
The other games' pages and cards are never rebuilt. Idempotent:
    python3 tools/bastion_boule.py
"""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import jeux_novembre as jn  # noqa: E402
import langues  # noqa: E402
from jeux_novembre_textes import FR, EN  # noqa: E402

GAME = ("b", "bastionboule", "Bastion Boule", "Bastion Boule", "bastionboule-icone.jpg",
        "lion-panel", jn.PRIV, "Bastion<br />Boule")
FOLDER = GAME[1]
TEXT_FIELDS = ("card", "genre", "tag", "desc", "h2", "p1", "p2", "f1", "f2", "f3")


def merge_texts() -> None:
    for line in (ROOT / "tools/bastion_textes.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        code, *values = line.split("|")
        path = ROOT / f"tools/langues_jeux/{code}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data.update({f"b.{f}": v for f, v in zip(TEXT_FIELDS, values)})
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def add_card(code: str) -> None:
    path = ROOT / ("index.html" if code == "fr" else f"{code}/index.html")
    html = path.read_text(encoding="utf-8")
    from accueil_grimoire import discover_label, save_home
    if 'href="/grimoire.css"' in html and "<!--bastionboule-->" in html:
        save_home(path, html, code)
        return
    html = re.sub(r"<!--bastionboule-->.*?<!--/bastionboule-->", "", html, flags=re.S)
    discover = discover_label(html)
    assets = re.search(r'<img src="([^"]*)royaume-icone\.jpg"', html).group(1)
    card = f"<!--bastionboule-->{jn.card_html(code, GAME, discover, assets)}<!--/bastionboule-->"
    end = "<!--/jeux-novembre-->"
    if html.count(end) != 1:
        raise SystemExit(f"{path}: game cards marker not found")
    save_home(path, html.replace(end, card + end, 1), code)


def main() -> None:
    merge_texts()
    jn.GAMES[:] = [GAME]  # load_texts / build only this game
    jn.T["fr"]["b"], jn.T["en"]["b"] = FR["b"], EN["b"]
    for code, _h, _n in langues.LANGS:
        if code not in ("fr", "en"):
            jn.load_texts(code)
        jn.NJ["build_page"](code, GAME)
        p = jn.NJ["page_path"](code, FOLDER)
        html = jn.add_faq(p.read_text(encoding="utf-8"))
        html = re.sub(r'(<h2 id="features-title">[^<]*</h2>)<p>[^<]*</p>', r"\1", html, count=1)
        p.write_text(html, encoding="utf-8")
        add_card(code)
    if FOLDER + "/" not in langues.GROUPS:
        langues.GROUPS.append(FOLDER + "/")
    jn.FOLDERS[:] = [FOLDER]
    jn.sitemap()
    print(f"{len(langues.LANGS)} languages, relinked {langues.link_all()} pages")


if __name__ == "__main__":
    main()
