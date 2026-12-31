#!/usr/bin/env python3
""""Play in your browser" for the games that have a real web build in /jouer/.

1. On the presentation page of each playable game, in every language, adds a
   gold button under the store buttons that opens the game in the browser
   (/jouer/<game>/). The label is translated for every language.
2. Gives each browser game screen (/jouer/<game>/index.html) a real title,
   a description and a canonical link, so Google can show it for
   "<game> online / free browser game" searches.
3. Adds the six game screens to sitemap.xml.

Only games with a build in /jouer/ get a button (no invented web version).
Idempotent. Run from the repository root after any rebuild of the game pages
(langues.py, nouveaux_jeux.py, google_play.py...):
    python3 tools/jouer_boutons.py
"""
from datetime import date
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent

# game folder -> (name, short French description for the game screen)
GAMES = {
    "serpentdesrunes": ("Serpent des Runes", "le jeu du serpent dans un royaume nordique enchanté : 120 niveaux, des runes à dévorer, des gardiens et des pouvoirs magiques."),
    "tailleurdenuages": ("Le Tailleur de Nuages", "découpez, tournez et posez des nuages pour relier les îles flottantes : 240 niveaux de casse-tête dans douze régions du ciel."),
    "royaumedesrunes": ("Royaume des Runes", "un casse-tête de blocs qui tombent dans un royaume de conte : réunissez quatre runes de la même couleur pour réveiller le royaume."),
    "gnomedescavernes": ("Le Gnome des Cavernes Enchantées", "réglez les aiguillages pour que chaque chariot de mine atteigne la sortie de sa couleur : 90 niveaux dans six cavernes."),
    "chateaudeslumieres": ("Le Château des Lumières", "tournez les miroirs et guidez les rayons de lumière vers les cristaux : 150 niveaux de casse-tête dans six mondes peints."),
    "rouagesenchantes": ("Les Rouages Enchantés", "casse-tête d'engrenages dans un royaume médiéval : posez chaque rouage sur le bon axe pour relier le moteur à la porte."),
}

# Games whose browser build lives in the separate repository
# entrepriseconte-ship-it/contegames-jeux (the site itself is at the 1 GB
# GitHub Pages limit). game folder -> (name, FR text, EN text, App Store id or "", Google Play package or "")
JEUX_URL = "https://entrepriseconte-ship-it.github.io/contegames-jeux/"
EXTERNAL = {
    "aeropistils": ("AéroPistils", "Un shoot’em up aérien féerique : 100 niveaux dans 10 mondes célestes, 10 boss et 5 avions à débloquer.",
                    "A fairy-tale aerial shoot’em up: 100 levels in 10 sky worlds, 10 bosses and 5 planes to unlock.", "id6846421193", "com.contegames.aeropistils"),
    "archeologuedesbrumes": ("L’Archéologue des Brumes", "Aventure, mémoire et déduction : 100 sites de fouilles dans les ruines de 10 civilisations antiques.",
                             "Adventure, memory and deduction: 100 dig sites in the ruins of 10 ancient civilisations.", "", "com.contegames.archeologuedesbrumes"),
    "billedevasion": ("Bille d’Évasion", "Le labyrinthe à bille en bois revisité : 100 plateaux, des ponts basculants et des murs électriques.",
                      "The wooden ball maze reinvented: 100 boards, tilting bridges and electric walls.", "id6846616484", "com.contegames.billedevasion"),
    "braceletdejade": ("Le Bracelet de Jade", "Jeu d’adresse dans la jungle maya : fais glisser le bracelet le long du serpent sans le toucher, 100 niveaux.",
                       "A skill game in the Mayan jungle: slide the bracelet along the snake without touching it, 100 levels.", "id6846709478", "com.contegames.braceletdejade"),
    "cirquedudernierfil": ("Le Cirque du Dernier Fil", "Trapèze volant à la Belle Époque : 100 numéros, des saltos et des cerceaux de feu.",
                           "Belle Époque flying trapeze: 100 acts, somersaults and rings of fire.", "id6846617461", "com.contegames.cirquedudernierfil"),
    "colonnesdolympe": ('Les Colonnes d’Olympe', 'Un jeu de mémoire et de précision dans la Grèce antique, avec 100 temples à rebâtir dans 5 cités mythologiques.',
        'A memory and precision game in ancient Greece, with 100 temples to rebuild in 5 mythical cities.', "id6846420361", "com.contegames.colonnesdolympe"),
    "corsairesarchipel": ('Les Corsaires de l’Archipel', 'Un jeu d’action navale 3D en temps réel, avec 100 missions sur 5 mers, des galions boss et un chantier naval.',
        'A real-time 3D naval action game, with 100 missions across 5 seas, boss galleons and a shipyard.', "id6846421206", ""),
    "dominoclubriviera": ('Domino Club – Riviera 1962', 'Un jeu de dominos Double-Six authentique sur une terrasse de 1962, avec 100 habitués à défier, des énigmes quotidiennes et 8 musiques cubaines.',
        'Authentic Double-Six dominoes on a 1962 terrace, with 100 regulars to challenge, daily puzzles and 8 Cuban music tracks.', "id6846421029", "com.contegames.dominoclubriviera"),
    "effetdomino": ('L’Effet Domino', 'Un casse-tête physique de réactions en chaîne, avec 100 parcours, des cloches, des aimants et des interrupteurs, et 3 couronnes à décrocher.',
        'A chain-reaction physics puzzle game, with 100 courses, bells, magnets and switches, and 3 crowns to win.', "id6846707601", "com.contegames.leffetdomino"),
    "grimoiredestroislunes": ('Le Grimoire des Trois Lunes', 'Un jeu de mémoire magique illustré à la main, avec 100 niveaux dans 10 chapitres, des paires, des trios et le pouvoir des Lunes.',
        'A hand-illustrated magic memory game, with 100 levels in 10 chapters, pairs, trios and the power of the Moons.', "id6846617292", "com.contegames.grimoiredestroislunes"),
    "ninoskate": ('Nino Skate', 'Un jeu de course et de figures de skateboard, avec 100 courses dans 90 décors du monde, 120 obstacles et 8 figures aériennes.',
        'A skateboard racing and tricks game, with 100 races in 90 settings around the world, 120 obstacles and 8 aerial tricks.', "id6846617563", "com.contegames.ninoskate"),
    "ombredubutin": ('L’Ombre du Butin', 'Un jeu d’infiltration tactique et de réflexion à l’ambiance Belle Époque, avec 100 missions dans des manoirs, musées et opéras.',
        'A tactical stealth and strategy game set in Belle Époque Paris, with 100 missions in manors, museums and opera houses.', "id6846617188", "com.contegames.ombredubutin"),
    "sousmarincorail": ('Le Sous-Marin de Corail', 'Une aventure sous-marine lumineuse, avec 100 missions dans 10 océans, des sauvetages, des perles et des trésors engloutis.',
        'A bright underwater adventure, with 100 missions in 10 oceans, rescues, pearls and sunken treasure.', "id6846617753", "com.contegames.sousmarincorail"),
    "tetesenfolie": ('Têtes en Folie !', 'Un jeu d’arcade de réflexes dans une fête foraine déjantée, avec 100 niveaux, des boss et 100 têtes à collectionner.',
        'A reflex arcade game in a crazy funfair, with 100 levels, bosses and 100 heads to collect.', "", "com.contegames.tetesenfolie"),
    "zeuslechat": ('Zeus le Chat', 'Une aventure aérienne féerique sur le dos d’un dragon blanc, avec 100 niveaux dans 8 royaumes et 8 boss.',
        'A magical aerial adventure on the back of a white dragon, with 100 levels in 8 kingdoms and 8 bosses.', "id6846706510", "com.contegames.zeuslechat"),
}

LABELS = {
    "fr": "Jouer dans le navigateur", "en": "Play in your browser", "es": "Jugar en el navegador",
    "es-mx": "Jugar en el navegador", "de": "Im Browser spielen", "it": "Gioca nel browser",
    "pt": "Jogar no navegador", "pt-br": "Jogar no navegador", "ja": "ブラウザで遊ぶ", "ko": "브라우저에서 플레이",
    "zh-cn": "在浏览器中畅玩", "zh-tw": "在瀏覽器中暢玩", "hi": "ब्राउज़र में खेलें", "id": "Main di browser",
    "ar": "العب في المتصفح", "tr": "Tarayıcıda oyna", "ru": "Играть в браузере", "nl": "Speel in je browser",
    "pl": "Graj w przeglądarce", "th": "เล่นในเบราว์เซอร์", "vi": "Chơi trên trình duyệt", "uk": "Грати в браузері",
    "sv": "Spela i webbläsaren", "ms": "Main dalam pelayar", "ro": "Joacă în browser", "el": "Παίξε στον browser",
    "cs": "Hrát v prohlížeči", "hu": "Játssz a böngészőben", "fi": "Pelaa selaimessa", "he": "שחקו בדפדפן",
    "da": "Spil i browseren", "nb": "Spill i nettleseren", "sk": "Hrať v prehliadači", "bg": "Играй в браузъра",
    "hr": "Igraj u pregledniku", "sl": "Igraj v brskalniku", "lt": "Žaisk naršyklėje", "lv": "Spēlē pārlūkā",
    "et": "Mängi brauseris", "ca": "Juga al navegador", "is": "Spilaðu í vafranum", "sr": "Играј у прегледачу",
    "fil": "Laruin sa browser", "af": "Speel in jou blaaier", "sw": "Cheza kwenye kivinjari", "bn": "ব্রাউজারে খেলুন",
    "ta": "உலாவியில் விளையாடுங்கள்", "kk": "Браузерде ойнау", "ka": "ითამაშე ბრაუზერში", "az": "Brauzerdə oyna",
    "sq": "Luaj në shfletues", "mk": "Играј во прелистувач", "hy": "Խաղալ դիտարկիչում", "uz": "Brauzerda oʻynash",
    "gl": "Xoga no navegador", "eu": "Jokatu nabigatzailean", "mr": "ब्राउझरमध्ये खेळा", "te": "బ్రౌజర్‌లో ఆడండి",
    "ne": "ब्राउजरमा खेल्नुहोस्", "si": "බ්‍රවුසරයේ ක්‍රීඩා කරන්න", "pa": "ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਖੇਡੋ", "gu": "બ્રાઉઝરમાં રમો",
    "kn": "ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಆಡಿ", "ml": "ബ്രൗസറിൽ കളിക്കൂ", "km": "លេងក្នុងកម្មវិធីរុករក", "lo": "ຫຼິ້ນໃນບຣາວເຊີ",
    "my": "ဘရောက်ဇာတွင် ကစားပါ", "mn": "Хөтөч дээр тоглох", "am": "በአሳሹ ውስጥ ይጫወቱ", "cy": "Chwarae yn y porwr",
    "fa": "در مرورگر بازی کنید", "ur": "براؤزر میں کھیلیں", "ga": "Imir sa bhrabhsálaí", "mt": "Ilgħab fil-browser",
    "lb": "Am Browser spillen", "be": "Гуляць у браўзеры", "jv": "Dolanan ing browser", "zu": "Dlala kusiphequluli",
    "ha": "Yi wasa a burauza", "so": "Ku ciyaar biraawsarka", "tg": "Дар браузер бозӣ кунед", "ky": "Браузерде ойноо",
    "tk": "Brauzerde oýna", "ku": "Di gerokê de bilîze", "yo": "Ṣeré lórí aṣàwákiri", "ig": "Kpọọ na ihe nchọgharị",
    "mg": "Milalao amin'ny navigateur", "sn": "Tamba mubrowser", "xh": "Dlala kwisikhangeli", "ny": "Sewerani mu msakatuli",
    "ceb": "Dula sa browser", "ht": "Jwe nan navigatè a", "mi": "Tākaro i te pūtirotiro", "sm": "Taʻalo i le browser",
    "st": "Bapala sebatling", "rw": "Kina muri mushakisha", "om": "Brawuzarii irratti taphadhu", "ti": "ኣብ መርበብ ተጻወት",
    "eo": "Ludu en la retumilo", "co": "Ghjucate in u navigatore", "as": "ব্ৰাউজাৰত খেলক", "or": "ବ୍ରାଉଜରରେ ଖେଳନ୍ତୁ",
    "ps": "په براوزر کې لوبه وکړئ", "sd": "برائوزر ۾ کيڏو", "fy": "Spylje yn 'e browser", "gd": "Cluich sa bhrabhsair",
    "tt": "Браузерда уйнау", "ln": "Sakana na navigateur", "wo": "Fóotal ci navigateur bi", "ak": "Di agoru wɔ browser no so",
    "bho": "ब्राउज़र में खेलीं", "mai": "ब्राउजरमे खेलू", "ug": "توركۆرگۈدە ئويناڭ", "yi": "שפּילט אין בלעטערער",
    "qu": "Navegadorpi pukllay", "gn": "Ehuga navegador-pe", "tn": "Tshameka mo sebatling", "lg": "Zannya mu browser",
    "bm": "Tulon kɛ navigateur kɔnɔ", "ba": "Браузерҙа уйнау", "ckb": "لە وێبگەڕدا یاری بکە", "dv": "ބްރައުޒަރުގައި ކުޅެލާ",
    "bo": "བཤར་ཆས་ནང་རྩེད་མོ་རྩེ།", "sa": "जालदर्शके क्रीडतु", "fo": "Spæl í kagaranum", "ay": "Navegador ukan anatma",
    "kok": "ब्राउझरांत खेळात", "haw": "E pāʻani ma ka mīkini huli pūnaewele", "ts": "Tlanga eka browser", "ee": "Fe le browser me",
    "nn": "Spel i nettlesaren", "br": "C'hoari er merdeer", "oc": "Jogar dins lo navegador", "sc": "Giogare in su navigadore",
    "rn": "Kina muri mushakisha", "kg": "Sakana na navigateur", "cv": "Браузерта выля", "os": "Хъаз браузеры",
    "ce": "Браузерехь ловзе", "ve": "Tamba kha bulausara",
}

COPY = re.compile(r'<div class="royal-copy">(.*?)</div>', re.S)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def languages() -> list[str]:
    return sorted(p.parent.parent.name for p in ROOT.glob("*/serpentdesrunes/index.html") if p.parent.parent.name not in ("jouer", "go")) + ["fr"]


def add_buttons() -> int:
    n = 0
    for code in languages():
        if code not in LABELS:
            sys.exit(f"{code}: no label")
        for game in list(GAMES) + list(EXTERNAL):
            path = ROOT / ("" if code == "fr" else code) / game / "index.html"
            if not path.exists():
                continue
            html = path.read_text(encoding="utf-8")
            if "button-browser" in html:
                continue
            m = COPY.search(html)
            if not m or "<div" in m.group(1):
                sys.exit(f"{path}: royal-copy not found")
            name = (GAMES.get(game) or EXTERNAL[game])[0]
            href = f"/jouer/{game}/" if game in GAMES else f"{JEUX_URL}{game}/"
            button = (f'<a class="button hero-play button-browser" href="{href}" '
                      f'aria-label="{esc(name)} - {esc(LABELS[code])}">🎮 {esc(LABELS[code])}</a>')
            html = html[:m.end(1)] + button + html[m.end(1):]
            path.write_text(html, encoding="utf-8")
            n += 1
    return n


def game_screens() -> int:
    n = 0
    for game, (name, desc) in GAMES.items():
        path = ROOT / "jouer" / game / "index.html"
        html = path.read_text(encoding="utf-8")
        if 'rel="canonical"' in html:
            continue
        title = f"{name} : jouer gratuitement en ligne · Conte Games Studio"
        meta = (f'<meta name="description" content="{esc(name)}, gratuit dans le navigateur, sans rien installer. {esc(desc[0].upper() + desc[1:])}">\n'
                f'<link rel="canonical" href="https://contegames.com/jouer/{game}/">\n'
                + ("" if 'rel="icon"' in html else '<link rel="icon" href="/favicon.ico">\n'))
        html, k = re.subn(r"<title>[^<]*</title>\n?", f"<title>{esc(title)}</title>\n" + meta, html, count=1)
        if not k:
            sys.exit(f"{path}: no <title>")
        path.write_text(html, encoding="utf-8")
        n += 1
    return n


def hub_cards() -> int:
    """Cards on /jouer/ for the games hosted in contegames-jeux."""
    path = ROOT / "jouer" / "index.html"
    html = path.read_text(encoding="utf-8")
    n = 0
    for game, (name, fr, en, ios, play) in EXTERNAL.items():
        if f'<article id="{game}">' in html:
            continue
        stores = []
        if ios:
            stores.append(f'<a class="store" href="https://apps.apple.com/app/{ios}?pt=129524141&amp;ct=site-jouer&amp;mt=8" aria-label="{esc(name)} - App Store">App Store (iPhone, iPad)</a>')
        if play:
            stores.append(f'<a class="store" href="https://play.google.com/store/apps/details?id={play}&amp;referrer=utm_source%3Dcontegames.com%26utm_medium%3Dsite%26utm_campaign%3Dsite-jouer" aria-label="{esc(name)} - Google Play">Google Play (Android)</a>')
        card = (f'<article id="{game}">\n<img src="/assets/{game}-icone.jpg" alt="{esc(name)}" width="220" height="220" loading="lazy">\n<div>\n'
                f'<h2>{esc(name)}</h2>\n<p>{esc(fr)}</p>\n<p lang="en"><strong>In English:</strong> {esc(en)}</p>\n'
                f'<p><a class="jouer" href="{JEUX_URL}{game}/">Jouer dans le navigateur · Play</a></p>\n'
                f'<p class="stores">Retrouvez « {esc(name)} » en application : {" ".join(stores)}</p>\n'
                f'<p><a href="../{game}/">Présentation du jeu</a></p>\n</div>\n</article>\n')
        anchor = "</div><!--/grille-->" if "</div><!--/grille-->" in html else "</main>"
        html = html.replace(anchor, card + anchor, 1)
        n += 1
    path.write_text(html, encoding="utf-8")
    return n


def sitemap() -> int:
    path = ROOT / "sitemap.xml"
    sm = path.read_text(encoding="utf-8")
    added = 0
    for game in GAMES:
        loc = f"<loc>https://contegames.com/jouer/{game}/</loc>"
        if loc in sm:
            continue
        sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{date.today()}</lastmod><priority>0.7</priority></url>\n</urlset>")
        added += 1
    path.write_text(sm, encoding="utf-8")
    return added


if __name__ == "__main__":
    print("buttons:", add_buttons(), "| game screens:", game_screens(), "| sitemap urls:", sitemap(), "| hub cards:", hub_cards())
