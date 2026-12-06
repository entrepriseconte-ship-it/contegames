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
    return sorted(p.parent.parent.name for p in ROOT.glob("*/serpentdesrunes/index.html") if p.parent.parent.name != "jouer") + ["fr"]


def add_buttons() -> int:
    n = 0
    for code in languages():
        if code not in LABELS:
            sys.exit(f"{code}: no label")
        for game in GAMES:
            path = ROOT / ("" if code == "fr" else code) / game / "index.html"
            if not path.exists():
                continue
            html = path.read_text(encoding="utf-8")
            if "button-browser" in html:
                continue
            m = COPY.search(html)
            if not m or "<div" in m.group(1):
                sys.exit(f"{path}: royal-copy not found")
            name = GAMES[game][0]
            button = (f'<a class="button hero-play button-browser" href="/jouer/{game}/" '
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
    print("buttons:", add_buttons(), "| game screens:", game_screens(), "| sitemap urls:", sitemap())
