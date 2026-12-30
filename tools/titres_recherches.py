#!/usr/bin/env python3
"""Titles and descriptions written from the words people type in Google (29/12/2026).

Pages: Le Tailleur de Nuages in 7 languages, COCOBOUM! in Korean (29/12), then 6 pages near
the first page with no click (30/12).

Search Console (01/12 -> 29/12/2026): the pages of Le Tailleur de Nuages are
shown for "cloud game" in several languages (« bulud oyunu » 85 times,
« бұлт ойын » 34, « bulut oʻyini » 31, « बादल वाला गेम » 12, « ហ្គេមពពក » 12,
« jogo das nuvens » 5...) around position 8, with no click. Their title said
"cloud and shape puzzle game". This script puts the searched words first and
says what makes people click: free, playable right away in the browser
(/jouer/tailleurdenuages/), or on Android.

Only the <title>, meta description and their Open Graph / Twitter copies
change. Idempotent; run again after any rebuild of these pages:
    python3 tools/titres_recherches.py
"""
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from langues import page_path  # noqa: E402

N = "Le Tailleur de Nuages"
# (language, page folder): (title, description)
PAGES = {
    ("az", "tailleurdenuages/"): (
        f"Bulud oyunu: pulsuz, brauzerdə oyna | {N}",
        f"Bulud oyunu {N}: brauzerdə pulsuz oyna və ya Android-ə yüklə. Səmanın 12 bölgəsində 240 tapmaca: buludları kəs, fırlat və yerləşdir."),
    ("uz", "tailleurdenuages/"): (
        f"Bulut oʻyini: bepul, brauzerda oʻynang | {N}",
        f"Bulut oʻyini {N}: brauzerda bepul oʻynang yoki Android’ga yuklab oling. Osmonning 12 ta hududida 240 ta boshqotirma: bulutlarni kes, bur va joylashtir."),
    ("kk", "tailleurdenuages/"): (
        f"Бұлт ойыны: тегін, браузерде ойна | {N}",
        f"{N} бұлт ойыны: браузерде тегін ойнаңыз немесе Android-қа жүктеп алыңыз. Аспанның 12 өлкесінде 240 басқатырғыш: бұлттарды кесіп, бұрып, орналастыр."),
    ("hi", "tailleurdenuages/"): (
        f"बादल वाला गेम: फ्री, ब्राउज़र में खेलें | {N}",
        f"बादल वाला गेम {N}: ब्राउज़र में फ्री खेलें या Android पर डाउनलोड करें। आसमान के 12 इलाक़ों में 240 पहेलियाँ: बादल काटें, घुमाएँ और रखें।"),
    ("ar", "tailleurdenuages/"): (
        f"لعبة الغيوم: مجانية، العب في المتصفح | {N}",
        f"لعبة الغيوم {N}: العب مجانًا في المتصفح أو حمّلها على أندرويد. ‏240 لغزًا في 12 منطقة من السماء: قصّ الغيوم وأدرها وضعها."),
    ("km", "tailleurdenuages/"): (
        f"ហ្គេមពពក៖ ឥតគិតថ្លៃ លេងក្នុងកម្មវិធីរុករក | {N}",
        f"ហ្គេមពពក {N}៖ លេងឥតគិតថ្លៃក្នុងកម្មវិធីរុករក ឬទាញយកលើ Android។ ល្បែងផ្គុំ 240 ក្នុង 12 តំបន់នៃមេឃ៖ កាត់ បង្វិល និងដាក់ពពក។"),
    ("pt-br", "tailleurdenuages/"): (
        f"Jogo das nuvens: grátis, jogue no navegador | {N}",
        f"Jogo das nuvens {N}: jogue grátis no navegador ou baixe no Android. 240 quebra-cabeças em 12 regiões do céu: corte, gire e encaixe as nuvens."),
    # 29/12/2026: COCOBOUM! in Korean (38 impressions in Korea, position 6.8, no click):
    # "버블팡" is the usual Korean name of bubble-pop games.
    ("ko", "cocoboum/"): (
        "무료 버블팡 게임 · 친구와 대결 | COCOBOUM!",
        "COCOBOUM!은 무료 버블팡 게임입니다. Android와 iPhone에서 버블을 터뜨리고 스테이지를 깨며 다른 플레이어와 대결하고 세계 순위에 도전하세요."),
    # 30/12/2026: pages near the first page with no click (Search Console 02/12 -> 30/12).
    # Same recipe as Mini Grand Prix in Japanese (22 clicks): the searched words first.
    # None keeps the page's description.
    ("ko", "minigrandprix/"): ("미니카 게임 · 무료 레이싱 | Mini Grand Prix", None),  # « 미니카 게임 »
    ("ko", "royaumedesrunes/"): ("무료 블록 퍼즐 게임 · 떨어지는 룬 블록 | Royaume des Runes", None),  # 34 impressions, position 4.4
    ("en", "petitdragon/"): ("Le Petit Dragon: free dragon platform game", None),  # « petit dragon », « le petit dragon »
    ("de", "petitdragon/"): ("Le Petit Dragon: kostenloses Drachen-Jump-’n’-Run", None),
    ("en", "studio/"): ("Conte Games Studio: independent French studio of free mobile games", None),  # 61 impressions, position 4.3
    ("fr", "mangafoot/"): ("Manga Foot : jeu de foot manga gratuit sur Android et iPhone", None),  # « manga foot »
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def main() -> None:
    for (code, folder), (title, desc) in PAGES.items():
        path = page_path(code, folder)
        html = path.read_text(encoding="utf-8")
        title, desc = esc(title), desc and esc(desc)
        html, n = re.subn(r"<title>[^<]*</title>", lambda _m: f"<title>{title}</title>", html, count=1)
        if n != 1:
            sys.exit(f"{code}/{folder}: <title> not found")
        for key, value in (('name="description"', desc), ('property="og:title"', title),
                           ('property="og:description"', desc), ('name="twitter:title"', title),
                           ('name="twitter:description"', desc)):
            if value is None:
                continue
            html = re.sub(rf'(<meta {key} content=")[^"]*(")', lambda m: m.group(1) + value + m.group(2), html, count=1)
        path.write_text(html, encoding="utf-8")
    print(f"{len(PAGES)} pages updated")


if __name__ == "__main__":
    main()
