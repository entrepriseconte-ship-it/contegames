#!/usr/bin/env python3
"""Fix the "When can I download it?" answer of game pages that already have a Google Play button.

Two cases: the answer still names only the App Store although both buttons are there, or it still says
"coming soon to iPhone and Android" although the Android button is there. The old answer is replaced,
both in the visible FAQ and in its JSON-LD. Languages without a full sentence in TEXTS get a short
line with only the store names, which is correct in any language. Idempotent.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# language folder: (on both stores, on Google Play only and iPhone soon)
TEXTS = {
    "": ("{n} est disponible dès maintenant sur l’App Store pour iPhone et sur Google Play pour Android : touchez le bouton de votre téléphone en haut de cette page pour le télécharger.",
         "{n} est disponible sur Google Play pour Android : le bouton de téléchargement est en haut de cette page. La version iPhone arrive bientôt sur l’App Store."),
    "en": ("{n} is available now on the App Store for iPhone and on Google Play for Android: tap your phone’s button at the top of this page to download it.",
           "{n} is available on Google Play for Android: the download button is at the top of this page. The iPhone version is coming soon to the App Store."),
    "ja": ("{n}はiPhone向けにApp Store、Android向けにGoogle Playで配信中です。このページ上部の、お使いのスマートフォン用ボタンからダウンロードできます。",
           "{n}はAndroid向けにGoogle Playで配信中です。このページの上部のボタンからダウンロードできます。iPhone版はまもなくApp Storeで公開されます。"),
    "es": ("{n} ya está disponible en App Store para iPhone y en Google Play para Android: toca el botón de tu teléfono en la parte superior de esta página para descargarlo.",
           "{n} está disponible en Google Play para Android: el botón de descarga está en la parte superior de esta página. La versión para iPhone llegará pronto a App Store."),
    "es-mx": ("{n} ya está disponible en App Store para iPhone y en Google Play para Android: toca el botón de tu teléfono en la parte superior de esta página para descargarlo.",
              "{n} está disponible en Google Play para Android: el botón de descarga está en la parte superior de esta página. La versión para iPhone llegará pronto a App Store."),
    "de": ("{n} ist ab sofort im App Store für iPhone und bei Google Play für Android erhältlich: Tippe oben auf dieser Seite auf den Button für dein Smartphone, um es herunterzuladen.",
           "{n} ist bei Google Play für Android erhältlich: Der Download-Button befindet sich oben auf dieser Seite. Die iPhone-Version erscheint bald im App Store."),
    "it": ("{n} è disponibile sull’App Store per iPhone e su Google Play per Android: tocca il pulsante del tuo telefono in cima a questa pagina per scaricarlo.",
           "{n} è disponibile su Google Play per Android: il pulsante per scaricarlo è in cima a questa pagina. La versione iPhone arriverà presto sull’App Store."),
    "pt": ("{n} já está disponível na App Store para iPhone e no Google Play para Android: toque no botão do seu telemóvel no topo desta página para descarregar.",
           "{n} está disponível no Google Play para Android: o botão de transferência está no topo desta página. A versão para iPhone chega em breve à App Store."),
    "pt-br": ("{n} já está disponível na App Store para iPhone e no Google Play para Android: toque no botão do seu celular no topo desta página para baixar.",
              "{n} está disponível no Google Play para Android: o botão de download está no topo desta página. A versão para iPhone chega em breve à App Store."),
    "nl": ("{n} is nu verkrijgbaar in de App Store voor iPhone en op Google Play voor Android: tik bovenaan deze pagina op de knop voor je telefoon om het te downloaden.",
           "{n} is verkrijgbaar op Google Play voor Android: de downloadknop staat bovenaan deze pagina. De iPhone-versie komt binnenkort in de App Store."),
    "pl": ("{n} jest już dostępna w App Store na iPhone’a i w Google Play na Androida: dotknij przycisku dla swojego telefonu u góry tej strony, aby ją pobrać.",
           "{n} jest dostępna w Google Play na Androida: przycisk pobierania znajduje się u góry tej strony. Wersja na iPhone’a wkrótce pojawi się w App Store."),
    "ko": ("{n}은(는) iPhone용 App Store와 Android용 Google Play에서 지금 받을 수 있습니다. 이 페이지 위쪽에서 사용 중인 휴대폰의 버튼을 눌러 다운로드하세요.",
           "{n}은(는) Android용 Google Play에서 받을 수 있습니다. 다운로드 버튼은 이 페이지 위쪽에 있습니다. iPhone 버전은 곧 App Store에 출시됩니다."),
    "zh-cn": ("{n} 现已在 App Store（iPhone）和 Google Play（Android）上架：点按本页顶部与你手机对应的按钮即可下载。",
              "{n} 已在 Google Play（Android）上架：下载按钮位于本页顶部。iPhone 版即将登陆 App Store。"),
    "zh-tw": ("{n} 現已在 App Store（iPhone）和 Google Play（Android）上架：點按本頁頂端與你手機對應的按鈕即可下載。",
              "{n} 已在 Google Play（Android）上架：下載按鈕位於本頁頂端。iPhone 版即將登上 App Store。"),
    "ru": ("{n} уже доступна в App Store для iPhone и в Google Play для Android: нажмите кнопку для своего телефона вверху этой страницы, чтобы скачать игру.",
           "{n} доступна в Google Play для Android: кнопка загрузки находится вверху этой страницы. Версия для iPhone скоро появится в App Store."),
    "uk": ("{n} уже доступна в App Store для iPhone та в Google Play для Android: натисніть кнопку для свого телефона вгорі цієї сторінки, щоб завантажити гру.",
           "{n} доступна в Google Play для Android: кнопка завантаження розташована вгорі цієї сторінки. Версія для iPhone незабаром з’явиться в App Store."),
    "tr": ("{n} artık iPhone için App Store’da ve Android için Google Play’de: indirmek için bu sayfanın üst kısmında telefonunuza uygun düğmeye dokunun.",
           "{n} Android için Google Play’de: indirme düğmesi bu sayfanın üst kısmındadır. iPhone sürümü yakında App Store’da."),
    "id": ("{n} kini tersedia di App Store untuk iPhone dan di Google Play untuk Android: ketuk tombol untuk ponselmu di bagian atas halaman ini untuk mengunduhnya.",
           "{n} tersedia di Google Play untuk Android: tombol unduh ada di bagian atas halaman ini. Versi iPhone akan segera hadir di App Store."),
    "vi": ("{n} hiện đã có trên App Store cho iPhone và Google Play cho Android: chạm vào nút dành cho điện thoại của bạn ở đầu trang này để tải về.",
           "{n} đã có trên Google Play cho Android: nút tải về ở đầu trang này. Phiên bản iPhone sẽ sớm có trên App Store."),
    "th": ("{n} พร้อมให้ดาวน์โหลดแล้วบน App Store สำหรับ iPhone และ Google Play สำหรับ Android: แตะปุ่มสำหรับโทรศัพท์ของคุณที่ด้านบนของหน้านี้",
           "{n} พร้อมให้ดาวน์โหลดบน Google Play สำหรับ Android: ปุ่มดาวน์โหลดอยู่ด้านบนของหน้านี้ เวอร์ชัน iPhone จะมาบน App Store เร็ว ๆ นี้"),
    "ar": ("{n} متوفرة الآن على App Store لأجهزة iPhone وعلى Google Play لأجهزة Android: اضغط على زر هاتفك في أعلى هذه الصفحة لتنزيلها.",
           "{n} متوفرة على Google Play لأجهزة Android: زر التنزيل في أعلى هذه الصفحة. نسخة iPhone ستصل قريبًا إلى App Store."),
    "hi": ("{n} अब iPhone के लिए App Store पर और Android के लिए Google Play पर उपलब्ध है: डाउनलोड करने के लिए इस पेज के ऊपर अपने फ़ोन वाला बटन दबाएँ।",
           "{n} Android के लिए Google Play पर उपलब्ध है: डाउनलोड बटन इस पेज के ऊपर है। iPhone संस्करण जल्द ही App Store पर आएगा।"),
    "sv": ("{n} finns nu i App Store för iPhone och på Google Play för Android: tryck på knappen för din telefon högst upp på sidan för att ladda ner.",
           "{n} finns på Google Play för Android: nedladdningsknappen finns högst upp på sidan. iPhone-versionen kommer snart till App Store."),
    "da": ("{n} kan nu hentes i App Store til iPhone og på Google Play til Android: tryk på knappen til din telefon øverst på siden for at hente det.",
           "{n} kan hentes på Google Play til Android: downloadknappen er øverst på siden. iPhone-versionen kommer snart i App Store."),
    "nb": ("{n} er nå tilgjengelig i App Store for iPhone og på Google Play for Android: trykk på knappen for telefonen din øverst på siden for å laste ned.",
           "{n} er tilgjengelig på Google Play for Android: nedlastingsknappen er øverst på siden. iPhone-versjonen kommer snart i App Store."),
    "fi": ("{n} on nyt saatavilla App Storesta iPhonelle ja Google Playsta Androidille: lataa se napauttamalla puhelimesi painiketta sivun yläosassa.",
           "{n} on saatavilla Google Playsta Androidille: latauspainike on sivun yläosassa. iPhone-versio tulee pian App Storeen."),
    "cs": ("{n} je nyní k dispozici v App Store pro iPhone a na Google Play pro Android: stáhnete ji klepnutím na tlačítko pro váš telefon v horní části stránky.",
           "{n} je k dispozici na Google Play pro Android: tlačítko ke stažení je v horní části stránky. Verze pro iPhone bude brzy v App Store."),
    "ro": ("{n} este disponibil acum în App Store pentru iPhone și pe Google Play pentru Android: atinge butonul telefonului tău din partea de sus a paginii pentru a-l descărca.",
           "{n} este disponibil pe Google Play pentru Android: butonul de descărcare este în partea de sus a paginii. Versiunea pentru iPhone ajunge în curând în App Store."),
    "hu": ("A(z) {n} már elérhető az App Store-ban iPhone-ra és a Google Playen Androidra: a letöltéshez koppints a telefonodnak megfelelő gombra az oldal tetején.",
           "A(z) {n} elérhető a Google Playen Androidra: a letöltés gomb az oldal tetején található. Az iPhone-verzió hamarosan megjelenik az App Store-ban."),
    "el": ("Το {n} είναι πλέον διαθέσιμο στο App Store για iPhone και στο Google Play για Android: πατήστε το κουμπί για το κινητό σας στο πάνω μέρος της σελίδας για λήψη.",
           "Το {n} είναι διαθέσιμο στο Google Play για Android: το κουμπί λήψης βρίσκεται στο πάνω μέρος της σελίδας. Η έκδοση για iPhone έρχεται σύντομα στο App Store."),
    "he": ("{n} זמין עכשיו ב-App Store ל-iPhone וב-Google Play ל-Android: להורדה, הקישו על הכפתור המתאים לטלפון שלכם בראש הדף.",
           "{n} זמין ב-Google Play ל-Android: כפתור ההורדה נמצא בראש הדף. גרסת ה-iPhone תגיע בקרוב ל-App Store."),
}
NEUTRAL = ("{n}: App Store (iPhone) · Google Play (Android) ↑", "{n}: Google Play (Android) ↑")


def faq_answers(page: str):
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        data = json.loads(block)
        if data.get("@type") == "FAQPage":
            return [q["acceptedAnswer"]["text"] for q in data["mainEntity"]]
    return []


def main() -> None:
    changed, neutral = 0, set()
    for path in sorted([*ROOT.glob("*/index.html"), *ROOT.glob("*/*/index.html")]):
        parts = path.relative_to(ROOT).parts
        lang = parts[0] if len(parts) == 3 else ""  # French pages sit at the root
        page = path.read_text(encoding="utf-8")
        if "play.google.com/store/apps/details" not in page:
            continue
        app = re.search(r'"@type":"SoftwareApplication","name":"((?:[^"\\]|\\.)*)"', page)
        if not app:
            continue
        name = json.loads(f'"{app.group(1)}"')
        on_app_store = "https://apps.apple.com/" in page
        for old in faq_answers(page):
            if "App Store" not in old or "Google" in old or old.startswith(name + ": "):
                continue
            # download answers only: "coming soon" names both platforms, "available" names the store and the button
            soon = "Android" in old
            if not soon and len(re.findall(r"App[\s-]*Store", old)) < 2:
                continue
            if soon and on_app_store:
                index = 0
            elif soon:
                index = 1
            elif on_app_store:
                index = 0
            else:
                continue
            if lang not in TEXTS:
                neutral.add(lang)
            new = TEXTS.get(lang, NEUTRAL)[index].format(n=name)
            updated = page.replace(json.dumps(old, ensure_ascii=False)[1:-1], json.dumps(new, ensure_ascii=False)[1:-1])
            for quote in (True, False):
                updated = updated.replace(">" + html.escape(old, quote=quote) + "<", ">" + html.escape(new, quote=quote) + "<")
            updated = updated.replace(">" + old + "<", ">" + new + "<")
            if updated != page:
                page = updated
                changed += 1
        path.write_text(page, encoding="utf-8")
    print(f"{changed} answers fixed; short store line used for {len(neutral)} languages")


if __name__ == "__main__":
    main()
