#!/usr/bin/env python3
"""Put a game's YouTube video in the large frame of its page, in every language (games built by
tools/jeux_novembre.py, tools/bastion_boule.py, tools/jeux_decembre.py, which show the icon there).

Same result as tools/nouveaux_jeux.py with the game in VIDEO: the icon (img.official-logo) becomes
the YouTube player, and a "Watch the video on YouTube" button (label taken from the language's own
Royaume des Mots Croisés page) ends the description frame. Idempotent.
Usage: python3 tools/video_page_jeu.py <folder> <YouTube id>
Also add the id to VIDEO in tools/nouveaux_jeux.py (game key) so a rebuild keeps it.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def main(folder: str, vid: str) -> None:
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
        raise SystemExit(f"bad YouTube id: {vid}")
    # language pages only: skip other folders holding the same game (e.g. jouer/<folder>/, the browser version)
    pages = [ROOT / folder / "index.html"] + sorted(p for p in ROOT.glob(f"*/{folder}/index.html")
                                                     if (p.parent.parent / "royaumedesmotscroises/index.html").exists())
    done = 0
    for page in pages:
        html = page.read_text(encoding="utf-8")
        if f"embed/{vid}" in html:
            continue
        tpl = (page.parent.parent / "royaumedesmotscroises/index.html").read_text(encoding="utf-8")
        label = re.search(r'class="button button-youtube"[^>]*>([^<]+)<', tpl).group(1)
        logo = re.search(r'<img class="official-logo"[^>]*alt="([^"]*)"[^>]*/>', html)
        if not logo:
            raise SystemExit(f"{page}: no icon in the large frame")
        frame = (f'<figure class="hero-video"><div class="video-frame"><iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" '
                 f'title="{logo.group(1)}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
                 'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div></figure>')
        html = html.replace(logo.group(0), frame, 1)
        button = (f'<p><a class="button button-youtube" href="https://www.youtube.com/shorts/{vid}" target="_blank" '
                  f'rel="noopener">{label}</a></p>')
        html, n = re.subn(r'(<section class="seo-game-guide.*?)</section>', lambda m: m.group(1) + button + "</section>", html, count=1, flags=re.S)
        if n != 1:
            raise SystemExit(f"{page}: no description frame")
        page.write_text(html, encoding="utf-8")
        done += 1
    print(f"{folder}: video {vid} on {done} pages")


if __name__ == "__main__":
    main(*sys.argv[1:3])
