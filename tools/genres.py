#!/usr/bin/env python3
"""Tri des jeux par genre (demande d'Anthony, 26/12/2026).

- Actualise les vitrines et les filtres de l'accueil en 140 langues.
  Conserve la navigation historique pour les anciens modèles de pages.
- Crée une page par genre (/genres/<cle>/, /en/genres/<cle>/, /de/genres/<cle>/…) qui reprend
  les cadres dorés de l'accueil, seulement pour les jeux du genre.
  Un jeu peut être dans plusieurs genres ; tous les jeux restent sur l'accueil.
- Ajoute les pages au sitemap.

Idempotent : relancer après chaque nouveau jeu (ajouter sa clé dans GENRES).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATE = "2026-12-26"

# Ordre d'affichage des boutons. Les jeux sont repérés par le lien de leur
# vignette (dossier du jeu) ou, pour les applis hors site, par un mot de l'URL.
GENRES = [
    ("casse-tete", "🧩", {
        "fr": ("Casse-tête & réflexion", "Casse-tête et jeux de réflexion gratuits",
               "Flèches, miroirs, engrenages, potions, labyrinthes : nos casse-tête et jeux de réflexion gratuits pour iPhone et Android."),
        "en": ("Puzzle & brain", "Free puzzle and brain games",
               "Arrows, mirrors, gears, potions and mazes: our free puzzle and brain games for iPhone and Android."),
    }, ["sauvequifleche", "tableauxensorceles", "royaumedesenigmes", "gnomedescavernes",
        "chateaudeslumieres", "tailleurdenuages", "rouagesenchantes", "royaumedesrunes",
        "lejardindessaisons", "labyrinthedeminos", "courrierdescourants", "manoirdesombres",
        "atelieralchimiste", "braceletdejade", "origamidesmondes", "billedevasion",
        "effetdomino", "jardinsdecristal", "cocoboum", "manoirdesobjetsperdus", "horlogerdesetoiles", "archeologuedesbrumes",
        "potionsetsortileges", "ombredubutin",
        "nousdefidathena", "brigadedescastors", "sceauxdejade", "echodesombres", "fiestadescouleurs"]),
    ("plateforme", "🐉", {
        "fr": ("Plateforme & aventure", "Jeux de plateforme et d'aventure gratuits",
               "Cours, saute, vole et explore : nos jeux de plateforme et d'aventure gratuits pour iPhone et Android."),
        "en": ("Platform & adventure", "Free platform and adventure games",
               "Run, jump, fly and explore: our free platform and adventure games for iPhone and Android."),
    }, ["petitdragon", "kirilepetitninja", "zeuslechat", "acroball", "origamidesmondes",
        "sousmarincorail", "cirquedudernierfil", "braceletdejade", "marinaliseusecartes",
        "calaca", "zafirvoleursables", "gardelune"]),
    ("action", "⚔️", {
        "fr": ("Action & arcade", "Jeux d'action et d'arcade gratuits",
               "Arène, canons, avions, duels et réflexes : nos jeux d'action et d'arcade gratuits pour iPhone et Android."),
        "en": ("Action & arcade", "Free action and arcade games",
               "Arenas, cannons, planes, duels and quick reflexes: our free action and arcade games for iPhone and Android."),
    }, ["caligulavsgladiators", "bastionboule", "chateauboum", "aeropistils", "rivermere",
        "voiedestroisgestes", "serpentdesrunes", "tonycontrelesgraffeurs", "cocoboum",
        "cirquedudernierfil", "corsairesarchipel", "aeronebula", "anouchkapoulevolante", "tetesenfolie", "ringlegends", "cielsdacier",
        "derbytitans", "lignedemick", "astresillage", "asdubiplan", "gardelune", "ithacabricks"]),
    ("sport", "🏁", {
        "fr": ("Sport & course", "Jeux de sport et de course gratuits",
               "Petites voitures, football, BMX, skate, boxe et bowling : nos jeux de sport et de course gratuits pour iPhone et Android."),
        "en": ("Sports & racing", "Free sports and racing games",
               "Tiny cars, football, BMX, skateboarding, boxing and bowling: our free sports and racing games for iPhone and Android."),
    }, ["minigrandprix", "mangafoot", "rouelibrebmx", "ninoskate", "ringlegends", "strikeclub", "derbytitans", "elandescimes", "pingchampion"]),
    ("societe", "♟️", {
        "fr": ("Jeux de société", "Jeux de société gratuits : échecs, dames, dominos, solitaire",
               "Échecs, dames, dominos et solitaire : nos jeux de société et de cartes gratuits pour iPhone et Android."),
        "en": ("Board games", "Free board games: chess, draughts, dominoes, solitaire",
               "Chess, draughts, dominoes and solitaire: our free board and card games for iPhone and Android."),
    }, ["legrandhotel", "dominoclubriviera", "solitaireroyal"]),
    ("mots-memoire", "📜", {
        "fr": ("Mots & mémoire", "Jeux de mots et de mémoire gratuits",
               "Mots croisés, énigmes et jeux de mémoire : nos jeux gratuits pour faire travailler l'esprit, sur iPhone et Android."),
        "en": ("Words & memory", "Free word and memory games",
               "Crosswords, riddles and memory games: free games to train your mind on iPhone and Android."),
    }, ["royaumedesmotscroises", "grimoiredestroislunes", "colonnesdolympe", "royaumedesenigmes", "archeologuedesbrumes", "manoirdesobjetsperdus",
      "motscroisesgrandbleu"]),
    ("applis", "✨", {
        "fr": ("Bien-être & applis", "Applis gratuites : bien-être, voyage et gestion",
               "Nos applis utiles : bien-être au quotidien, guide de voyage en France et logiciel de devis et factures."),
        "en": ("Wellbeing & apps", "Free apps: wellbeing, travel and business",
               "Our useful apps: daily wellbeing, a travel guide to France and a quotes and invoices tool."),
    }, ["mieuxchaquejour", "acotedetoi", "factoreo"]),
]

UI = {
    "fr": {"label": "Trier par genre", "all": "Tous les jeux", "back": "← Tous les jeux sur l'accueil",
           "count": "{n} jeux dans ce genre", "count1": "1 jeu dans ce genre", "home": "Accueil", "genres": "Genres"},
    "en": {"label": "Browse by genre", "all": "All games", "back": "← All games on the home page",
           "count": "{n} games in this genre", "count1": "1 game in this genre", "home": "Home", "genres": "Genres"},
}
sys.path.insert(0, str(ROOT / "tools"))
import langues  # noqa: E402

LANG_DIR = {code: ("" if code == "fr" else f"{code}/") for code, _h, _n in langues.LANGS}
HREFLANG = {code: h for code, h, _n in langues.LANGS}


def load_texts():
    """Autres langues : tools/genres_textes.txt, une ligne par langue :
    code|label|all|back|count|count1|home|titre ({name})|description ({name}, {n})|7 noms de genre."""
    for line in (ROOT / "tools/genres_textes.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        f = line.split("|")
        code, label, all_, back, count, count1, home, title, desc = f[:9]
        UI[code] = {"label": label, "all": all_, "back": back, "count": count, "count1": count1,
                    "home": home, "genres": label}
        for (key, emoji, texts, games), name in zip(GENRES, f[9:]):
            texts[code] = (name, title.replace("{name}", name), desc.replace("{name}", name))


load_texts()

CARD_RE = re.compile(r'<article class="project-card[^"]*".*?</article>', re.S)


def card_key(card):
    m = re.search(r'class="project-thumb" href="(?:\.\./)?([a-z0-9]+)/', card)
    if m:
        return m.group(1)
    if "factoreo" in card:
        return "factoreo"
    if "6837904130" in card or "acotedetoi" in card:
        return "acotedetoi"
    return None


def genre_nav(lang, prefix, current=None):
    ui = UI[lang]
    items = []
    for key, emoji, texts, games in GENRES:
        name = texts[lang][0]
        cur = ' aria-current="page"' if key == current else ""
        items.append(f'<a class="genre-chip" href="{prefix}genres/{key}/"{cur}>'
                     f'<span aria-hidden="true">{emoji}</span> {name}</a>')
    if current:
        items.insert(0, f'<a class="genre-chip genre-all" href="{prefix}#projets">{ui["all"]}</a>')
    return (f'<nav class="genre-nav" aria-label="{ui["label"]}"><p class="genre-title">{ui["label"]}</p>'
            f'<div class="genre-chips">{"".join(items)}</div></nav>')


def add_to_home(lang):
    path = ROOT / LANG_DIR[lang] / "index.html"
    html = path.read_text(encoding="utf-8")
    if 'href="/grimoire.css"' in html:
        from accueil_grimoire import transform
        updated = transform(html, lang)
        if updated != html:
            path.write_text(updated, encoding="utf-8")
        return updated
    html = re.sub(r"<!--genres-->.*?<!--/genres-->", "", html, flags=re.S)
    block = "<!--genres-->" + genre_nav(lang, "") + "<!--/genres-->"
    anchor = "<!--/hero-featured-->"
    if anchor not in html:
        sys.exit(f"{path}: repère {anchor} introuvable")
    html = html.replace(anchor, anchor + block, 1)
    html = html.replace("styles.css?v=16", "styles.css?v=17")
    path.write_text(html, encoding="utf-8")
    return html


def framed_card(card, original, home):
    """Restituer le décor des genres, sans exporter les filtres de l'accueil."""
    from accueil_grimoire import CONTENT, ICON, compact, restore_link
    from factoreo import FRAME
    from google_play import PLAY_ICON

    attrs = re.search(r'data-tags="([^"]*)"', card)
    if not attrs:
        return card
    if original and compact(original, attrs[1].split(), '<span class="discover">' in card) == card:
        return original
    card = CONTENT.sub(FRAME + '<div class="project-content">', restore_link(card))
    apple = ICON.search(home)
    if apple:
        card = re.sub(r'(<a class="button button-store button-appstore" [^>]+>)',
                      lambda m: m[1] + apple[0], card)
    return re.sub(r'(<a class="button button-appstore button-play" [^>]+>)',
                  lambda m: m[1] + PLAY_ICON, card)


def build_page(lang, home, key, emoji, texts, games):
    name, title, desc = texts[lang]
    ui = UI[lang]
    desc = desc.replace("{n}", str(len(games)))
    d = LANG_DIR[lang]
    url = f"https://contegames.com/{d}genres/{key}/"
    cards = {}
    for c in CARD_RE.findall(home):
        k = card_key(c)
        if k and k not in cards:
            cards[k] = c
    missing = [g for g in games if g not in cards]
    if missing:
        sys.exit(f"{lang}/{key}: cadres introuvables sur l'accueil : {missing}")
    order = [k for k in cards if k in games]
    out = ROOT / d / "genres" / key / "index.html"
    if 'href="/grimoire.css"' in home:
        # Ces pages gardent leur en-tête, leur pied et leur feuille de style historiques.
        # Réutiliser le genre voisin comme modèle lors de la création d'un nouveau genre.
        template = out if out.exists() else out.parents[1] / "casse-tete/index.html"
        previous = template.read_text(encoding="utf-8")
        old = {card_key(c): c for c in CARD_RE.findall(previous)}
        body_cards = "\n".join(framed_card(cards[k], old.get(k), home) for k in order)
        if out.exists() and list(old) == order:
            new = re.sub(r'(<div class="projects projects-genre">).*?(</article>)\s*</div>',
                         lambda m: m[1] + "\n" + body_cards + "\n        </div>", previous, count=1, flags=re.S)
            new = re.sub(r'(<p class="eyebrow">).*?(</p>)',
                         lambda m: m[1] + (ui["count1"] if len(order) == 1 else ui["count"].format(n=len(order))) + m[2],
                         new, count=1)
            if new != previous:
                out.write_text(new, encoding="utf-8")
            return url
        home = re.sub(r'\s*<base [^>]*>', '', previous)
    else:
        body_cards = "\n".join(cards[k] for k in order)

    head_end = home.index("<main>")
    head = home[:head_end]
    # Nettoyage de l'en-tête : titre, description, URL, pas de hreflang ni de JSON-LD de l'accueil
    head = re.sub(r"<title>.*?</title>", f"<title>{title} | Conte Games Studio</title>", head, flags=re.S)
    for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        head = re.sub(rf'<meta {attr} content="[^"]*"', f'<meta {attr} content="{desc}"', head)
    for attr in ('property="og:title"', 'name="twitter:title"'):
        head = re.sub(rf'<meta {attr} content="[^"]*"', f'<meta {attr} content="{title} | Conte Games Studio"', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{url}"', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*"', f'<meta property="og:url" content="{url}"', head)
    head = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*"\s*/?>', "", head)
    head = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)
    head = re.sub(r'\s*<link rel="preload" href="[^"]*studio-hero[^"]*"[^>]*>', "", head)
    alt = "".join(f'\n    <link rel="alternate" hreflang="{HREFLANG[c]}" href="https://contegames.com/{LANG_DIR[c]}genres/{key}/" />'
                  for c in LANG_DIR)
    alt += f'\n    <link rel="alternate" hreflang="x-default" href="https://contegames.com/genres/{key}/" />'
    base = f'\n    <base href="/{d}" />'
    head = head.replace('<meta charset="utf-8" />', '<meta charset="utf-8" />' + base, 1)
    head = head.replace(f'<link rel="canonical" href="{url}" />', f'<link rel="canonical" href="{url}" />' + alt, 1)
    home_url = f"https://contegames.com/{d}"
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList",'
          f'"itemListElement":[{{"@type":"ListItem","position":1,"name":"{ui["home"]}","item":"{home_url}"}},'
          f'{{"@type":"ListItem","position":2,"name":"{name}","item":"{url}"}}]}}</script>\n  ')
    head = head.replace("</head>", ld + "</head>", 1)

    n = len(order)
    count = ui["count1"] if n == 1 else ui["count"].format(n=n)
    main = f'''<main>
      <section class="hero genre-hero page-width" aria-labelledby="genre-title">
        <div class="royal-panel framed-panel genre-panel">
          <div class="parchment" aria-hidden="true"></div>
          <div class="frame-art" aria-hidden="true"><span class="frame-top"></span><span class="frame-middle"></span><span class="frame-bottom"></span></div>
          <div class="genre-head">
            <p class="eyebrow">{count}</p>
            <h1 id="genre-title">{name}</h1>
            <p class="genre-intro">{desc}</p>
            {genre_nav(lang, "", current=key)}
            <a class="discover genre-back" href="#projets">{ui["back"]}</a>
          </div>
        </div>
      </section>
      <section class="projects-section page-width" id="genre-jeux" aria-labelledby="genre-title">
        <div class="projects projects-genre">
{body_cards}
        </div>
      </section>
    </main>
'''
    foot = home[home.index("<footer"):]
    foot = "    " + foot
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + main + foot, encoding="utf-8")
    return url


def update_sitemap(urls):
    path = ROOT / "sitemap.xml"
    xml = path.read_text(encoding="utf-8")
    new = ""
    for u in urls:
        if f"<loc>{u}</loc>" not in xml:
            new += f"  <url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>\n"
    if new:
        xml = xml.replace("</urlset>", new + "</urlset>", 1)
        path.write_text(xml, encoding="utf-8")


def main():
    urls = []
    for lang in LANG_DIR:
        home = add_to_home(lang)
        for key, emoji, texts, games in GENRES:
            urls.append(build_page(lang, home, key, emoji, texts, games))
    update_sitemap(urls)
    print(f"{len(urls)} pages de genre écrites")


if __name__ == "__main__":
    main()
