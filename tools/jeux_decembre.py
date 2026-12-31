#!/usr/bin/env python3
"""Add the 15 games found public on the App Store and/or Google Play on 11/12/2026, in every language.

Same layout as the games of 13/11/2026 (tools/jeux_novembre.py) and Bastion Boule:
- texts: French/English in tools/jeux_decembre_textes.py; every other language in
  tools/jeux_decembre/*.txt (code|key|card|genre|tag|desc|h2|p1|p2|f1|f2|f3), merged into
  tools/langues_jeux/<code>.json as "<key>.<field>";
- each page is built in every language that has its texts, the cards are added at the end of the
  game cards of the home page (block <!--jeux-decembre-->, before <!--/jeux-novembre-->);
- once every language exists: sitemap + hreflang, then tools/sortie_appstore.py (App Store button)
  and tools/google_play.py (Google Play button) put the real store buttons.
The other games' pages and cards are never rebuilt. Idempotent:  python3 tools/jeux_decembre.py

To add new games WITHOUT touching the pages and cards already online (videos, texts edited by hand):
    python3 tools/jeux_decembre.py --only=key1,key2
builds only those games' pages and inserts only their cards at the end of the December block.
"""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import jeux_novembre as jn  # noqa: E402
import langues  # noqa: E402
from jeux_decembre_textes import FR, EN  # noqa: E402

P = jn.PRIV
GAMES = [
    ("lejardindessaisons", "lejardindessaisons", "Le Jardin des Saisons", "Le Jardin des Saisons", "lejardindessaisons-icone.jpg", "nature-panel", P, "Le Jardin<br />des Saisons"),
    ("acroball", "acroball", "Acroball", "Acroball : Odyssée 3D", "acroball-icone.jpg", "tableaux-panel", [], "Acroball"),
    ("legrandhotel", "legrandhotel", "Le Grand Hôtel", "Le Grand Hôtel : Échecs", "legrandhotel-icone.jpg", "lion-panel", P, "Le Grand<br />Hôtel"),
    ("labyrinthedeminos", "labyrinthedeminos", "Le Labyrinthe de Minos", "Le Labyrinthe de Minos", "labyrinthedeminos-icone.jpg", "dragon-panel", P, "Le Labyrinthe<br />de Minos"),
    ("chateauboum", "chateauboum", "Château Boum !", "Château Boum !", "chateauboum-icone.jpg", "tableaux-panel", P, "Château<br />Boum !"),
    ("courrierdescourants", "courrierdescourants", "Le Courrier des Courants", "Le Courrier des Courants", "courrierdescourants-icone.jpg", "lion-panel", P, "Le Courrier<br />des Courants"),
    ("manoirdesombres", "manoirdesombres", "Manoir des Ombres", "Manoir des Ombres", "manoirdesombres-icone.jpg", "dragon-panel", P, "Manoir<br />des Ombres"),
    ("atelieralchimiste", "atelieralchimiste", "L’Atelier de l’Alchimiste", "L'Atelier de l'Alchimiste", "atelieralchimiste-icone.jpg", "nature-panel", P, "L’Atelier<br />de l’Alchimiste"),
    ("braceletdejade", "braceletdejade", "Le Bracelet de Jade", "Le Bracelet de Jade", "braceletdejade-icone.jpg", "nature-panel", P, "Le Bracelet<br />de Jade"),
    ("origamidesmondes", "origamidesmondes", "L’Origami des Mondes", "L'Origami des Mondes", "origamidesmondes-icone.jpg", "tableaux-panel", [], "L’Origami<br />des Mondes"),
    ("minigrandprix", "minigrandprix", "Mini Grand Prix", "Mini Grand Prix", "minigrandprix-icone.jpg", "lion-panel", [], "Mini<br />Grand Prix"),
    ("mangafoot", "mangafoot", "Manga Foot", "Manga Foot : Éclairs FC", "mangafoot-icone.jpg", "dragon-panel", [], "Manga Foot"),
    ("rouelibrebmx", "rouelibrebmx", "Roue Libre BMX", "Roue Libre BMX", "rouelibrebmx-icone.jpg", "nature-panel", [], "Roue Libre<br />BMX"),
    ("tonycontrelesgraffeurs", "tonycontrelesgraffeurs", "Tony Contre Les Graffeurs", "Tony Contre Les Graffeurs", "tonycontrelesgraffeurs-icone.jpg", "tableaux-panel", P, "Tony Contre<br />Les Graffeurs"),
    ("rivermere", "rivermere", "Rivermere", "Rivermere : Les 4 Poings", "rivermere-icone.jpg", "lion-panel", P, "Rivermere"),
    # added 14/12/2026 (App Store id6846421193; Google Play not public yet)
    ("aeropistils", "aeropistils", "AéroPistils", "AéroPistils : Brigade Nuages", "aeropistils-icone.jpg", "dragon-panel", P, "AéroPistils"),
    # added 16/12/2026 (App Store id6846706510; Google Play not public yet)
    ("zeuslechat", "zeuslechat", "Zeus le Chat", "Zeus le Chat", "zeuslechat-icone.jpg", "nature-panel", [], "Zeus<br />le Chat"),
    # added 16/12/2026 (App Store and Google Play)
    ("grimoiredestroislunes", "grimoiredestroislunes", "Le Grimoire des Trois Lunes", "Le Grimoire des Trois Lunes", "grimoiredestroislunes-icone.jpg", "dragon-panel", [], "Le Grimoire<br />des Trois Lunes"),
    # added 18/12/2026 (App Store; Google Play not public yet)
    ("billedevasion", "billedevasion", "Bille d’Évasion", "Bille d'Évasion", "billedevasion-icone.jpg", "tableaux-panel", P, "Bille<br />d’Évasion"),
    ("colonnesdolympe", "colonnesdolympe", "Les Colonnes d’Olympe", "Les Colonnes d'Olympe", "colonnesdolympe-icone.jpg", "lion-panel", P, "Les Colonnes<br />d’Olympe"),
    ("sousmarincorail", "sousmarincorail", "Le Sous-Marin de Corail", "Le Sous-Marin de Corail", "sousmarincorail-icone.jpg", "nature-panel", P, "Le Sous-Marin<br />de Corail"),
    # added 18/12/2026 (App Store; Google Play not public yet; privacy pages on jeux.contegames.com)
    ("ninoskate", "ninoskate", "Nino Skate", "Nino Skate", "ninoskate-icone.jpg", "tableaux-panel", [], "Nino<br />Skate"),
    ("dominoclubriviera", "dominoclubriviera", "Domino Club – Riviera 1962", "Domino Club - Riviera 1962", "dominoclubriviera-icone.jpg", "lion-panel", [], "Domino Club<br />Riviera 1962"),
    # added 20/12/2026: App Store (L'Effet Domino id6846707601, Les Jardins de Cristal id6847042045) and
    # Le Cirque du Dernier Fil (App Store id6846617461 + Google Play), put back at Anthony's request
    ("cirquedudernierfil", "cirquedudernierfil", "Le Cirque du Dernier Fil", "Le Cirque du Dernier Fil", "cirquedudernierfil-icone.jpg", "dragon-panel", [], "Le Cirque<br />du Dernier Fil"),
    ("effetdomino", "effetdomino", "L’Effet Domino", "L'Effet Domino", "effetdomino-icone.jpg", "tableaux-panel", [], "L’Effet<br />Domino"),
    ("jardinsdecristal", "jardinsdecristal", "Les Jardins de Cristal", "Les Jardins de Cristal", "jardinsdecristal-icone.jpg", "nature-panel", [], "Les Jardins<br />de Cristal"),
    # added 26/12/2026 (store listings checked 26/12/2026): App Store
    ("manoirdesobjetsperdus", "manoirdesobjetsperdus", "Le Manoir des Objets Perdus", "Le Manoir des Objets Perdus", "manoirdesobjetsperdus-icone.jpg", "dragon-panel", [], "Le Manoir<br />des Objets Perdus"),
    ("corsairesarchipel", "corsairesarchipel", "Les Corsaires de l’Archipel", "Les Corsaires de l'Archipel", "corsairesarchipel-icone.jpg", "lion-panel", [], "Les Corsaires<br />de l’Archipel"),
    ("horlogerdesetoiles", "horlogerdesetoiles", "L’Horloger des Étoiles", "L'Horloger des Étoiles", "horlogerdesetoiles-icone.jpg", "tableaux-panel", [], "L’Horloger<br />des Étoiles"),
    # added 26/12/2026: Google Play only
    ("aeronebula", "aeronebula", "AÉRO-NÉBULA", "AÉRO-NÉBULA", "aeronebula-icone.jpg", "dragon-panel", [], "AÉRO-NÉBULA"),
    ("anouchkapoulevolante", "anouchkapoulevolante", "Anouchka, la Poule Volante", "Anouchka, la Poule Volante", "anouchkapoulevolante-icone.jpg", "nature-panel", [], "Anouchka,<br />la Poule Volante"),
    ("archeologuedesbrumes", "archeologuedesbrumes", "L’Archéologue des Brumes", "L'Archéologue des Brumes", "archeologuedesbrumes-icone.jpg", "lion-panel", [], "L’Archéologue<br />des Brumes"),
    ("marinaliseusecartes", "marinaliseusecartes", "Marina, Liseuse de Cartes", "Marina, Liseuse de Cartes", "marinaliseusecartes-icone.jpg", "tableaux-panel", [], "Marina,<br />Liseuse de Cartes"),
    ("solitaireroyal", "solitaireroyal", "Solitaire Royal", "Solitaire Royal", "solitaireroyal-icone.jpg", "lion-panel", [], "Solitaire<br />Royal"),
    ("ringlegends", "ringlegends", "Ring Legends : Boxe", "Ring Legends : Boxe", "ringlegends-icone.jpg", "dragon-panel", [], "Ring Legends<br />Boxe"),
    ("strikeclub", "strikeclub", "Strike Club : Bowling 3D", "Strike Club : Bowling 3D", "strikeclub-icone.jpg", "nature-panel", [], "Strike Club<br />Bowling 3D"),
    ("tetesenfolie", "tetesenfolie", "Têtes en Folie !", "Têtes en Folie !", "tetesenfolie-icone.jpg", "tableaux-panel", [], "Têtes<br />en Folie !"),
    # added 27/12/2026 (store listings checked 27/12/2026): Google Play (L'Ombre du Butin also App Store id6846617188)
    ("cielsdacier", "cielsdacier", "Ciels d’Acier", "Ciels d'Acier", "cielsdacier-icone.jpg", "dragon-panel", [], "Ciels<br />d’Acier"),
    ("motscroisesgrandbleu", "motscroisesgrandbleu", "Mots Croisés du Grand Bleu", "Mots Croisés du Grand Bleu", "motscroisesgrandbleu-icone.jpg", "nature-panel", [], "Mots Croisés<br />du Grand Bleu"),
    ("potionsetsortileges", "potionsetsortileges", "Marina : Potions et Sortilèges", "Marina : Potions et Sortilèges", "potionsetsortileges-icone.jpg", "tableaux-panel", [], "Marina : Potions<br />et Sortilèges"),
    ("ombredubutin", "ombredubutin", "L’Ombre du Butin", "L'Ombre du Butin", "ombredubutin-icone.jpg", "lion-panel", [], "L’Ombre<br />du Butin"),
    # added 30/12/2026 (store listings checked 30/12/2026): App Store (+ Google Play for Castors, Derby, Astre-Sillage)
    ("nousdefidathena", "nousdefidathena", "NOÛS – Le défi d’Athéna", "NOÛS - Le défi d'Athéna", "nousdefidathena-icone.jpg", "lion-panel", [], "NOÛS<br />Le défi d’Athéna"),
    ("brigadedescastors", "brigadedescastors", "La Brigade des Castors", "La Brigade des Castors", "brigadedescastors-icone.jpg", "nature-panel", [], "La Brigade<br />des Castors"),
    ("derbytitans", "derbytitans", "Derby Titans", "Derby Titans", "derbytitans-icone.jpg", "dragon-panel", [], "Derby<br />Titans"),
    ("lignedemick", "lignedemick", "La Ligne de Mick", "La Ligne de Mick", "lignedemick-icone.jpg", "tableaux-panel", [], "La Ligne<br />de Mick"),
    ("sceauxdejade", "sceauxdejade", "Les Sceaux de Jade", "Les Sceaux de Jade", "sceauxdejade-icone.jpg", "nature-panel", [], "Les Sceaux<br />de Jade"),
    ("astresillage", "astresillage", "ASTRE-SILLAGE", "ASTRE-SILLAGE", "astresillage-icone.jpg", "dragon-panel", [], "ASTRE-SILLAGE"),
    # added 30/12/2026: Google Play only
    ("asdubiplan", "asdubiplan", "L’As du Biplan", "L'As du Biplan", "asdubiplan-icone.jpg", "lion-panel", [], "L’As<br />du Biplan"),
    ("calaca", "calaca", "Calaca : Portes du Soleil", "Calaca : Portes du Soleil", "calaca-icone.jpg", "tableaux-panel", [], "Calaca<br />Portes du Soleil"),
    ("echodesombres", "echodesombres", "L’Écho des Ombres", "L'Écho des Ombres", "echodesombres-icone.jpg", "dragon-panel", [], "L’Écho<br />des Ombres"),
    ("elandescimes", "elandescimes", "Élan des Cimes", "Élan des Cimes : Ski 3D", "elandescimes-icone.jpg", "nature-panel", [], "Élan<br />des Cimes"),
    ("fiestadescouleurs", "fiestadescouleurs", "Fiesta des Couleurs", "Fiesta des Couleurs", "fiestadescouleurs-icone.jpg", "tableaux-panel", [], "Fiesta<br />des Couleurs"),
    ("gardelune", "gardelune", "Garde-Lune", "Garde-Lune", "gardelune-icone.jpg", "lion-panel", [], "Garde-Lune"),
    ("pingchampion", "pingchampion", "Ping! Champion", "Ping! Champion", "pingchampion-icone.jpg", "dragon-panel", [], "Ping!<br />Champion"),
    ("zafirvoleursables", "zafirvoleursables", "Zafir : Voleur des Sables", "Zafir : Voleur des Sables", "zafirvoleursables-icone.jpg", "nature-panel", [], "Zafir<br />Voleur des Sables"),
    ("ithacabricks", "ithacabricks", "Les Briques d’Ithaque", "Les Briques d'Ithaque", "ithacabricks-icone.jpg", "tableaux-panel", [], "Les Briques<br />d’Ithaque"),
]
FOLDERS = [g[1] for g in GAMES]
KEYS = [g[0] for g in GAMES]


def merge_texts() -> set:
    """Merge tools/jeux_decembre/*.txt into tools/langues_jeux; return the complete languages."""
    by_code = {}
    for f in sorted((ROOT / "tools/jeux_decembre").glob("*.txt")):
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            code, key, *values = line.split("|")
            if key not in KEYS or len(values) != len(jn.FIELDS):
                raise SystemExit(f"{f.name}:{n}: bad line ({code}|{key}, {len(values)} fields)")
            by_code.setdefault(code, {}).update({f"{key}.{fld}": v.strip() for fld, v in zip(jn.FIELDS, values)})
    for code, values in by_code.items():
        path = ROOT / f"tools/langues_jeux/{code}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data.update(values)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return {c for c, v in by_code.items() if all(f"{k}.card" in v for k in KEYS)}


def add_cards(code: str) -> None:
    path = ROOT / ("index.html" if code == "fr" else f"{code}/index.html")
    html = path.read_text(encoding="utf-8")
    if 'href="/grimoire.css"' in html and "<!--jeux-decembre-->" in html:
        append_cards(code, GAMES)
        return
    html = re.sub(r"<!--jeux-decembre-->.*?<!--/jeux-decembre-->", "", html, flags=re.S)
    from accueil_grimoire import discover_label, save_home
    discover = discover_label(html)
    assets = re.search(r'<img src="([^"]*)royaume-icone\.jpg"', html).group(1)
    cards = "".join(jn.card_html(code, g, discover, assets) for g in GAMES)
    end = "<!--/jeux-novembre-->"
    if html.count(end) != 1:
        raise SystemExit(f"{path}: game cards marker not found")
    save_home(path, html.replace(end, f"<!--jeux-decembre-->{cards}<!--/jeux-decembre-->" + end, 1), code)


def append_cards(code: str, games: list) -> None:
    """Insert the cards of `games` at the end of the December block, leaving the other cards alone."""
    path = ROOT / ("index.html" if code == "fr" else f"{code}/index.html")
    html = path.read_text(encoding="utf-8")
    from accueil_grimoire import discover_label, save_home
    discover = discover_label(html)
    assets = re.search(r'<img src="([^"]*)royaume-icone\.jpg"', html).group(1)
    cards = "".join(jn.card_html(code, g, discover, assets) for g in games
                    if f'<a class="project-thumb" href="{g[1]}/">' not in html)
    end = "<!--/jeux-decembre-->"
    if html.count(end) != 1:
        raise SystemExit(f"{path}: December block not found")
    save_home(path, html.replace(end, cards + end, 1), code)


def add_llms() -> None:
    """llms.txt: one line per game (English page description), before the Studio section."""
    path = ROOT / "llms.txt"
    text = path.read_text(encoding="utf-8")
    lines = []
    for key, folder, name, store_name, *_ in GAMES:
        url = f"https://contegames.com/en/{folder}/"
        if f"({url})" in text:
            continue
        desc = re.search(r'<meta name="description" content="([^"]*)"',
                         (ROOT / "en" / folder / "index.html").read_text(encoding="utf-8")).group(1)
        lines.append(f"- [{store_name}]({url}): {desc}")
    if lines:
        path.write_text(text.replace("\n\n## Studio", "\n" + "\n".join(lines) + "\n\n## Studio", 1), encoding="utf-8")


def main() -> None:
    only = None
    for arg in sys.argv[1:]:
        if arg.startswith("--only="):
            only = set(arg[len("--only="):].split(","))
    ready = merge_texts() | {"fr", "en"}
    jn.GAMES[:] = GAMES
    games = GAMES if only is None else [g for g in GAMES if g[0] in only]
    for k in KEYS:
        jn.T["fr"][k], jn.T["en"][k] = FR[k], EN[k]
    done = 0
    for code, _h, _n in langues.LANGS:
        if code not in ready:
            continue
        if code not in ("fr", "en"):
            jn.load_texts(code)
        for game in games:
            jn.NJ["build_page"](code, game)
            p = jn.NJ["page_path"](code, game[1])
            html = jn.add_faq(p.read_text(encoding="utf-8"))
            html = re.sub(r'(<h2 id="features-title">[^<]*</h2>)<p>[^<]*</p>', r"\1", html, count=1)
            p.write_text(html, encoding="utf-8")
        if only is None:
            add_cards(code)
        else:
            append_cards(code, games)
        done += 1
    if done < len(langues.LANGS):
        print(f"{done} languages built; hreflang, sitemap and store buttons wait for every language")
        return
    for f in FOLDERS:
        if f + "/" not in langues.GROUPS:
            langues.GROUPS.append(f + "/")
    jn.FOLDERS[:] = FOLDERS
    jn.LASTMOD = "2026-12-30"
    jn.sitemap()
    add_llms()
    print(f"{done} languages, relinked {langues.link_all()} pages")
    import sortie_appstore
    import google_play
    sortie_appstore.main()
    google_play.main()


if __name__ == "__main__":
    main()
