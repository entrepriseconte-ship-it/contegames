#!/usr/bin/env python3
"""Reconstruit les vitrines depuis les cartes publiées, sans modifier les fiches.

Après un ajout de carte, classer le jeu dans genres.GENRES puis exécuter
python tools/accueil_grimoire.py ou tools/genres.py pour refaire aussi les genres.
Les huit derniers jeux du catalogue, hors applis, composent les nouveautés.
"""
from html import escape, unescape
from pathlib import Path
import re
import enseigne

from genres import CARD_RE, GENRES, LANG_DIR, ROOT, UI, card_key
from jouer_boutons import EXTERNAL, GAMES, JEUX_URL, LABELS

ORDER = ("casse-tete", "action", "plateforme", "sport", "mots-memoire", "societe", "applis")
TEXT = {}
for line in Path(__file__).with_name("grimoire_textes.txt").read_text(encoding="utf-8").splitlines():
    code, *labels = line.split("|")
    if len(labels) != 7 or not all(labels) or code in TEXT:
        raise ValueError(line)
    TEXT[code] = list(map(escape, labels))

INTRO = {
    "fr": ("Flèches, miroirs, engrenages, potions et labyrinthes.", "Arènes, canons, avions et duels.",
           "Cours, saute, vole et explore.", "Voitures, foot, BMX, skate, boxe et bowling.",
           "Mots croisés, énigmes et mémoire."),
    "en": ("Arrows, mirrors, gears, potions and mazes.", "Arenas, cannons, planes and duels.",
           "Run, jump, fly and explore.", "Cars, football, BMX, skating, boxing and bowling.",
           "Crosswords, riddles and memory games."),
    "ar": ("أسهم ومرايا وتروس وجرعات ومتاهات.", "ساحات ومدافع وطائرات ومبارزات.",
           "اركض واقفز وحلّق واستكشف.", "سيارات وكرة قدم ودراجات وتزلج وملاكمة وبولينغ.",
           "كلمات متقاطعة وألغاز وألعاب ذاكرة."),
    "ja": ("矢、鏡、歯車、魔法の薬と迷路。", "闘技場、大砲、飛行機と決闘。", "走って、跳んで、飛んで、探検しよう。",
           "車、サッカー、BMX、スケート、ボクシング、ボウリング。", "クロスワード、なぞなぞと記憶ゲーム。"),
}
# Les scripts de publication insèrent encore des cartes avec cadres et logos SVG.
FRAME = re.compile(r'(<article [^>]+>)\s*<div class="parchment".*?(?=<div class="project-content")', re.S)
CONTENT = re.compile(r'<div class="project-content"[^>]*>')
ICON = re.compile(r'<svg class="apple-logo".*?</svg>', re.S)
DISCOVER = re.compile(r'<a class="discover" href="([^"]+/)">(.*?)</a>', re.S)


def info(card):
    href, src = re.search(r'class="project-thumb" href="([^"]+)"[^>]*>\s*<img src="([^"]+)"', card).groups()
    title = re.search(r'<h3[^>]*>(.*?)</h3>', card, re.S)[1]
    translated = re.search(r'<span class="title-translation">([^<]+)', title)
    title = translated[1] if translated else re.sub(r'<[^>]+>', ' ', title)
    return href, src, " ".join(title.split())


def restore_link(card):
    href = info(card)[0]
    return re.sub(r'<span class="discover">(.*?)</span>', rf'<a class="discover" href="{href}">\1</a>', card)


def compact(card, tags, in_shelf):
    key = card_key(card)
    card = ICON.sub("", FRAME.sub(r"\1", card))
    card = CONTENT.sub(f'<div class="project-content" id="jeu-{key}" data-tags="{" ".join(tags)}">', card)
    # Déplacer le deuxième lien de la carte dans la vitrine. L'icône reste cliquable.
    if in_shelf:
        card = DISCOVER.sub(r'<span class="discover">\2</span>', card)
    elif '<span class="discover">' in card:
        card = restore_link(card)
    return card


def tile(url, src, title, size):
    return (f'<a href="{url}"><img loading="lazy" decoding="async" src="{src}" alt="" width="{size}" height="{size}">'
            f'<bdi>{title}</bdi>' + ('<small dir="ltr">iPhone · Android</small>' if size == 150 else '') + '</a>')


def catalogue(lang, cards):
    title, search, new, all_, _, online, _ = TEXT[lang]
    groups = {key: (escape(unescape(names[lang][0])), members) for key, _, names, members in GENRES}
    games = {k: info(c) for k, c in cards.items()}
    tags = {k: [g for g in ORDER if k in groups[g][1]] for k in games}
    unknown = [k for k in games if not tags[k]]
    if unknown:
        raise ValueError(f"{lang} — ajouter à GENRES : {unknown}")
    for k in [k for k in games if "applis" not in tags[k]][-8:]:
        tags[k].append("new")
    shelves = []
    used = set()
    for i, genre in enumerate(ORDER[:5]):
        name, members = groups[genre]
        keys = [k for k in games if k in members]
        n = len(keys)
        link = UI[lang]["count"].format(n=n)
        if lang == "fr":
            link = f"Voir les {n} jeux"
        elif lang == "en":
            link = f"See all {n} games"
        # Exemples tirés des titres localisés en l'absence d'accroche dédiée.
        desc = INTRO[lang][i] if lang in INTRO else " · ".join(f'<bdi>{games[k][2]}</bdi>' for k in keys[:2])
        row = []
        for key in keys:
            url, src, label = games[key]
            # Un jeu multigenre renvoie ensuite à sa carte pour ne pas multiplier les liens.
            row.append(tile(f"#jeu-{key}" if key in used else url, src, label, 150))
            used.add(key)
        shelves.append(f'<section class="shelf" aria-labelledby="g-{genre}"><div class="shelf-head">'
                       f'<i aria-hidden="true">0{i+1}</i><h2 id="g-{genre}">{name}</h2><p>{desc}</p>'
                       f'<a href="genres/{genre}/">{escape(link)} <span aria-hidden="true">→</span></a></div>'
                       f'<div class="shelf-row">{"".join(row)}</div></section>')
    web = []
    for key in GAMES:
        tags[key].append("web")
        _, src, label = games[key]
        web.append(tile(f"/jouer/{key}/", src, label, 96))
    for key in EXTERNAL:  # jeux hébergés dans le dépôt contegames-jeux
        if key not in games:
            continue
        tags[key].append("web")
        _, src, label = games[key]
        web.append(tile(f"{JEUX_URL}{key}/", src, label, 96))
    banner = "Joue dans ton navigateur" if lang == "fr" else escape(LABELS[lang])
    sub = {"fr": "Sans rien installer, sur ordinateur et mobile.",
           "en": "On desktop or mobile, with no installation.",
           "ar": "على الكمبيوتر والهاتف من دون تثبيت.",
           "ja": "パソコンやスマホで、インストール不要。"}.get(lang, "Mobile · PC")
    shelves.append(f'<section id="en-ligne"><div><h2>{banner}</h2><p>{sub}</p></div>'
                   f'<div class="web-row">{"".join(web)}</div></section>')
    others = "".join(f'<a href="genres/{g}/">{groups[g][0]} <span aria-hidden="true">→</span></a>' for g in ORDER[5:])
    shelves.append(f'<nav class="autres-genres">{others}</nav>')
    filters = [("all", all_), ("web", online), ("new", new)] + [(g, groups[g][0]) for g in ORDER]
    buttons = "".join(f'<button type="button" aria-pressed="{"true" if k == "all" else "false"}" '
                      f'data-filter="{k}">{name}</button>' for k, name in filters)
    controls = (f'<div class="catalog-head"><h2>{title}</h2><label hidden>{search}'
                f'<input type="search" dir="auto" autocomplete="off"></label></div>'
                f'<div class="filters" hidden>{buttons}</div>'
                f'<output aria-live="polite" hidden></output>')
    return "".join(shelves), controls, {k: compact(c, tags[k], k in used) for k, c in cards.items()}


def migrate(html, lang):
    """Adapter une fois le cadre de page, conserver les blocs éditoriaux à l'identique."""
    html = re.sub(r'<link rel="preload" href="[^"]+\.ttf"[^>]*>', '', html)
    html = re.sub(r'<script src="[^"]*ambience\.js[^"]*" defer></script>', '', html)
    html = re.sub(r'<div class="landscape".*?</div>|<button class="motion-control".*?</button>', '', html, flags=re.S)
    html = re.sub(r'<link rel="stylesheet" href="[^"]*styles.css[^"]*" />',
                  '<link rel="stylesheet" href="/grimoire.css"><script defer src="/grimoire.js"></script>', html)
    if "studio-hero-medieval.webp" not in html:
        html = html.replace("</head>", '<link rel="preload" href="/assets/studio-hero-medieval.webp" as="image"></head>')
    html = re.sub(r'<img class="official-logo"[^>]+>', '', html)
    html = re.sub(r'(<a class="brand"[^>]*>)', r'\1<img class="official-logo" src="/assets/apple-touch-icon.png" alt="" width="48" height="48"><bdi>', html)
    html = html.replace("Games Studio</span></a>", "Games Studio</span></bdi></a>", 1)
    html = html.replace('<div class="nav-links">', '<div class="nav-links"><a href="#genres">'
                        + escape(UI[lang]["genres"]) + '</a>', 1)
    html = re.sub(r'<!--genres-->.*?<!--/genres-->', '', html, flags=re.S)
    html = html.replace('<section class="projects-section', '<div id="genres" class="page-width"></div><!--/vitrines-->'
                        '<section class="projects-section', 1)
    html = html.replace('<div class="projects">', '<!--catalogue--><!--/catalogue--><div class="projects">', 1)
    html = html.replace('<div class="hero-featured">', '<!--actions--><!--/actions--><div class="hero-featured">', 1)
    html = re.sub(r'<a class="button hero-play".*?</a>', '', html)
    if 'class="footer-cat"' not in html:
        html = html.replace('<nav class="footer-links"', '<img class="footer-cat" src="/assets/maine-coon-pied.webp"'
                            ' alt="Maine Coon" loading="lazy" width="360" height="204"><nav class="footer-links"')
    html = html.replace('<nav class="footer-links"', '<a dir="ltr" href="mailto:contegamesstudio@gmail.com">'
                        'contegamesstudio@gmail.com</a><nav class="footer-links"')
    return html


def transform(html, lang):
    if 'href="/grimoire.css"' not in html:
        html = migrate(html, lang)
    cards = CARD_RE.findall(html)
    by_key = {card_key(card): card for card in cards}
    if not cards or None in by_key or len(by_key) != len(cards):
        raise ValueError(f"{lang} : cartes manquantes, inconnues ou en double")
    shelves, controls, updated = catalogue(lang, by_key)
    html = CARD_RE.sub(lambda m: updated[card_key(m[0])], html)
    browse, online, privacy = TEXT[lang][-3:]
    actions = f'<div class="actions"><a href="#projets">{browse}</a><a href="#en-ligne">{online}</a></div>'
    for start, end, block in (('<!--actions-->', '<!--/actions-->', actions),
                              ('<div id="genres" class="page-width">', '</div><!--/vitrines-->', shelves),
                              ('<!--catalogue-->', '<!--/catalogue-->', controls)):
        left, right = html.index(start) + len(start), html.index(end)
        html = html[:left] + block + html[right:]
    if 'mentions-legales.html#confidentialite' not in html:
        end = html.index('</nav>', html.index('<nav class="footer-links"'))
        html = html[:end] + f'<a href="/mentions-legales.html#confidentialite" hreflang="fr">{privacy}</a>' + html[end:]
    # Pas de « Studio indépendant · Saint-Chamond » en haut de l'accueil (demande d'Anthony du 31/12)
    html = re.sub(r'(<div class="royal-copy">\s*)<p class="eyebrow">[^<]*</p>\s*', r'\1', html, count=1)
    # Grimoire de la librairie Conte Studio Édition, tout en haut à droite
    html = re.sub(r'<!--librairie-->.*?<!--/librairie-->', '', html, flags=re.S)
    end = html.index('</details></nav>') + len('</details></nav>')
    html = html[:end] + LIBRAIRIE + html[end:]
    html = re.sub(r'^[ \t]+$', '', html, flags=re.M)
    return enseigne.transform(html, lang)


LIBRAIRIE = ('<!--librairie--><a class="librairie" href="https://livres.contegames.com/" '
             'title="Conte Studio Édition" aria-label="Conte Studio Édition">'
             '<img src="/assets/librairie-grimoire.webp" alt="" width="48" height="48"></a><!--/librairie-->')


def refresh(html, lang):
    """Les autres générateurs peuvent aussi travailler sur un ancien accueil."""
    return transform(html, lang) if 'href="/grimoire.css"' in html else html


def save_home(path, html, lang):
    updated = refresh(html, lang)
    if updated != path.read_text(encoding="utf-8"):
        path.write_text(updated, encoding="utf-8")


def discover_label(html):
    card = next(c for c in CARD_RE.findall(html) if card_key(c) == "royaumedesmotscroises")
    return re.search(r'class="discover"[^>]*>([^<]*)<', card)[1]


def add_missing(path, lang, html, cards, marker):
    """Les anciens lots ne doivent ni effacer les suivants, ni réinitialiser leurs boutiques."""
    existing = {card_key(c) for c in CARD_RE.findall(html)}
    extra = "".join(card for card in cards if card_key(card) not in existing)
    if html.count(marker) != 1:
        raise ValueError(f"{path} : repère {marker} introuvable")
    save_home(path, html.replace(marker, extra + marker, 1), lang)


def main():
    if TEXT.keys() != LANG_DIR.keys():
        raise ValueError(TEXT.keys() ^ LANG_DIR.keys())
    for game in GAMES:
        if not (ROOT / 'jouer' / game / 'index.html').is_file():
            raise ValueError(game)
    changes = 0
    for lang, directory in LANG_DIR.items():
        path = ROOT / directory / 'index.html'
        before = path.read_text(encoding="utf-8")
        after = transform(before, lang)
        if after != before:
            path.write_text(after, encoding="utf-8")
            changes += 1
    print(f"{len(LANG_DIR)} accueils, {changes} modifiés")


if __name__ == "__main__":
    main()
