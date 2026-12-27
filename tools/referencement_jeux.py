#!/usr/bin/env python3
"""Titres et descriptions Google des pages de jeux visées (recherches du 27/12/2026).

Ne change que <title>, description, og: et twitter: ; le texte visible reste le même.
Idempotent. A relancer depuis la racine du dépôt après toute reconstruction des pages
(jeux_novembre.py, nouveaux_jeux.py, langues.py...) :
    python3 tools/referencement_jeux.py
"""
from html import escape
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent

# page -> (titre, description)
PAGES = {
    "courrierdescourants": (
        "Le Courrier des Courants : jeu de vent, girouettes et planeur",
        "Orientez les girouettes, puis lancez votre lettre pliée en planeur jusqu’à la boîte rouge : 100 niveaux dans 5 mondes. Disponible sur Android, bientôt sur iPhone."),
    "tailleurdenuages": (
        "Le Tailleur de Nuages : jeu de nuages à découper, en ligne",
        "Découpez, tournez et posez des nuages pour relier des îles flottantes. Gratuit dans le navigateur, 240 niveaux. Disponible sur Android, bientôt sur iPhone."),
    "tonycontrelesgraffeurs": (
        "Tony Contre Les Graffeurs : jeu de peintre et de graffitis",
        "Effacez les graffitis de 100 monuments dans 10 régions de France, rouleau en main, avant la fin du chrono. Disponible sur iPhone et Android."),
    "rouagesenchantes": (
        "Les Rouages Enchantés : jeu d’engrenages en ligne gratuit",
        "Jeu d’engrenages gratuit dans le navigateur, sans installation : posez les rouages et relancez les machines d’un royaume figé. Disponible sur iPhone et Android."),
    "gnomedescavernes": (
        "Gnome des Cavernes : jeu d’aiguillage et de chariots de mine",
        "Réglez les aiguillages pour mener chaque chariot à la sortie de sa couleur. 90 niveaux, gratuit en ligne. Disponible sur iPhone et Android."),
    "caligulavsgladiators": (
        "Caligula vs Gladiators : jeu de gladiateurs iPhone et Android",
        None),
    "chateaudeslumieres": (
        "Le Château des Lumières : jeu de miroirs et de lumière en ligne",
        "Tournez les miroirs et guidez la lumière jusqu’aux cristaux : 150 niveaux, gratuit dans le navigateur. Disponible sur iPhone et Android."),
    "en/tailleurdenuages": (
        "Cloud cutting puzzle game, free in browser | Le Tailleur de Nuages",
        "Cut, rotate and place clouds to link floating islands. Free in your browser, 240 levels. Available on Android, coming soon to iPhone."),
    "en/gnomedescavernes": (
        "Mine cart switch puzzle, free in browser | Gnome des Cavernes",
        "Set the switches and guide every mine cart to the exit of its colour. 90 levels, free in your browser. Free Android / iPhone game."),
    "en/rouagesenchantes": (
        "Medieval gear puzzle, free in browser | Les Rouages Enchantés",
        "Place the gears and carry the energy to restart a medieval kingdom’s machines. Free in your browser, nothing to install. Free Android / iPhone game."),
}


def main() -> None:
    n = 0
    for page, (title, desc) in PAGES.items():
        path = ROOT / page / "index.html"
        old = html = path.read_bytes().decode("utf-8")
        html, k = re.subn(r"<title>[^<]*</title>", lambda m: f"<title>{escape(title)}</title>", html, count=1)
        if not k:
            sys.exit(f"{path}: <title> introuvable")
        for names, value in ((("og:title", "twitter:title"), title),
                             (("description", "og:description", "twitter:description"), desc)):
            if value is None:
                continue
            for name in names:
                html, k = re.subn(r'(<meta (?:name|property)="' + re.escape(name) + r'" content=")[^"]*(")',
                                  lambda m: m.group(1) + escape(value) + m.group(2), html, count=1)
                if not k and not name.startswith("twitter:"):
                    sys.exit(f"{path}: {name} introuvable")
        if html != old:
            path.write_bytes(html.encode("utf-8"))
            n += 1
    print("pages modifiées :", n)


if __name__ == "__main__":
    main()
