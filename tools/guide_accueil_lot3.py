"""Home guide texts, batch 3 (11/12/2026): the next 10 languages by Google
impressions without a guide yet (Search Console 13/11 -> 11/12): sv, he, nl,
az, mn, pl, hu, zh-tw, hi, ro. Same structure as batch 2 (genres, browser
games, four questions). Imported by guide_accueil.py.
"""

PLAYABLE = "[serpentdesrunes], [tailleurdenuages], [royaumedesrunes], [gnomedescavernes], [chateaudeslumieres]"

T3 = {}

T3["sv"] = dict(
    title="Conte Games Studio | Gratis spel för iPhone och Android: pussel, hjärngympa, korsord",
    desc="Gratis mobilspel för iPhone och Android: pusselspel, hjärngympa, korsord, gåtor, arkadspel och spel som går att spela i webbläsaren, från en oberoende fransk studio med handmålad stil.",
    h2="Gratis spel för iPhone och Android",
    intro="Conte Games Studio är en oberoende spelstudio i Saint-Chamond i Frankrike. Studion gör gratis mobilspel i handmålade världar fulla av drakar, slott och magi: hjärngympa, pussel, ordspel, gåtor, arkadspel och en app för välmående. Varje spel har en egen sida med video och nedladdningslänkar.",
    cats=[
        ("Pusselspel och hjärngympa", "[sauvequifleche], där du ska få bort varje pil från brädet, [gnomedescavernes] och dess järnvägsväxlar, [royaumedesrunes] och dess fallande runblock, [chateaudeslumieres] och dess speglar som leder ljuset, [bastionboule] och dess kanon som fäller fästningar. Redan på Android, snart på iPhone: [rouagesenchantes] och [tailleurdenuages]."),
        ("Pussel", "[tableauxensorceles]: 50 tavlor att lägga som vanligt pussel eller skjutpussel, utan reklam."),
        ("Korsord och gåtor", "[royaumedesmotscroises] för att lösa korsord och bygga en medeltida by, [royaumedesenigmes] för att para ihop symboler och besegra bossar."),
        ("Arkad- och actionspel", "[cocoboum] för att spräcka bubblor i dueller, [caligulavsgladiators] för att slåss på arenan, [serpentdesrunes], ett ormspel med en drake, och [petitdragon], ett handmålat plattformsspel."),
        ("Välmående", "[mieuxchaquejour], en app med yoga och kost för att bli lite bättre varje dag."),
    ],
    play=("Spela i webbläsaren", "Sex spel går att spela gratis direkt i webbläsaren, på dator eller mobil, utan att installera något: " + PLAYABLE + " och [rouagesenchantes]. [jouer]", "Spela nu i webbläsaren"),
    faq=[
        ("Är spelen från Conte Games Studio gratis?", "Ja. Alla spel och appar från studion är gratis att ladda ner."),
        ("Vilka telefoner kan jag spela på?", "Spelen kommer ut för iPhone och iPad på App Store, och de flesta finns även för Android på Google Play. Knapparna för varje spel leder direkt till rätt butik."),
        ("Måste jag installera något för att spela?", "Inte nödvändigtvis: sex spel kan spelas direkt i webbläsaren på contegames.com/jouer/. De andra laddar du ner gratis från App Store eller Google Play."),
        ("Vem gör spelen?", "Conte Games Studio, en oberoende studio som Anthony grundade i Saint-Chamond i Frankrike. Du kan skriva till contegamesstudio@gmail.com."),
    ],
)

T3["he"] = dict(
    title="Conte Games Studio | משחקים חינמיים לאייפון ולאנדרואיד: פאזלים, חידות, תשבצים",
    desc="משחקי מובייל חינמיים לאייפון ולאנדרואיד: משחקי פאזל, חידות היגיון, תשבצים, משחקי ארקייד ומשחקים שאפשר לשחק בדפדפן, מסטודיו צרפתי עצמאי בסגנון מצויר ביד.",
    h2="משחקים חינמיים לאייפון ולאנדרואיד",
    intro="Conte Games Studio הוא סטודיו עצמאי למשחקים בעיר סן-שאמון שבצרפת. הסטודיו יוצר משחקי מובייל חינמיים בעולמות מצוירים ביד, מלאים בדרקונים, טירות וקסם: חידות היגיון, פאזלים, משחקי מילים, משחקי ארקייד ואפליקציה לבריאות. לכל משחק יש עמוד משלו עם סרטון וקישורי הורדה.",
    cats=[
        ("משחקי חשיבה וחידות היגיון", "[sauvequifleche], שבו מוציאים כל חץ מהלוח, [gnomedescavernes] ומסילות הרכבת שלו, [royaumedesrunes] וגושי הרונות הנופלים, [chateaudeslumieres] והמראות שמכוונות את האור, [bastionboule] והתותח שמפיל מבצרים. כבר באנדרואיד, ובקרוב באייפון: [rouagesenchantes] ו-[tailleurdenuages]."),
        ("פאזלים", "[tableauxensorceles]: ‏50 ציורים להרכבה כפאזל רגיל או כפאזל הזזה, בלי פרסומות."),
        ("תשבצים וחידות", "[royaumedesmotscroises] לפתרון תשבצים ולבניית כפר מימי הביניים, [royaumedesenigmes] להתאמת סמלים ולניצחון על בוסים."),
        ("ארקייד ואקשן", "[cocoboum] לפיצוץ בועות בדו-קרב, [caligulavsgladiators] לקרבות בזירה, [serpentdesrunes], משחק נחש עם דרקון, ו-[petitdragon], משחק פלטפורמה מצויר ביד."),
        ("בריאות", "[mieuxchaquejour], אפליקציית יוגה ותזונה כדי להשתפר קצת בכל יום."),
    ],
    play=("משחקים בדפדפן", "את שישה מהמשחקים אפשר לשחק בחינם ישירות בדפדפן, במחשב או בטלפון, בלי להתקין כלום: " + PLAYABLE + " ו-[rouagesenchantes]. [jouer]", "לשחק עכשיו בדפדפן"),
    faq=[
        ("האם המשחקים של Conte Games Studio חינמיים?", "כן. את כל המשחקים והאפליקציות של הסטודיו אפשר להוריד בחינם."),
        ("באילו טלפונים אפשר לשחק?", "המשחקים יוצאים לאייפון ולאייפד ב-App Store, ורובם גם לאנדרואיד ב-Google Play. הכפתורים של כל משחק מובילים ישר לחנות המתאימה."),
        ("צריך להתקין משהו כדי לשחק?", "לא בהכרח: את שישה מהמשחקים אפשר לשחק ישירות בדפדפן בכתובת contegames.com/jouer/. את השאר מורידים בחינם מ-App Store או מ-Google Play."),
        ("מי יוצר את המשחקים?", "Conte Games Studio, סטודיו עצמאי שהקים Anthony בסן-שאמון שבצרפת. אפשר לכתוב אל contegamesstudio@gmail.com."),
    ],
)

T3["nl"] = dict(
    title="Conte Games Studio | Gratis spelletjes voor iPhone en Android: puzzels, breinbrekers",
    desc="Gratis mobiele spellen voor iPhone en Android: puzzelspellen, breinbrekers, kruiswoordpuzzels, raadsels, arcadespellen en spellen die je in de browser kunt spelen, van een onafhankelijke Franse studio met een handgeschilderde stijl.",
    h2="Gratis spellen voor iPhone en Android",
    intro="Conte Games Studio is een onafhankelijke gamestudio in Saint-Chamond, Frankrijk. De studio maakt gratis mobiele spellen in handgeschilderde werelden vol draken, kastelen en magie: breinbrekers, puzzels, woordspellen, raadsels, arcadespellen en een welzijnsapp. Elk spel heeft een eigen pagina met een video en downloadlinks.",
    cats=[
        ("Puzzelspellen en breinbrekers", "[sauvequifleche], waarin je elke pijl van het bord haalt, [gnomedescavernes] met zijn spoorwissels, [royaumedesrunes] met zijn vallende runenblokken, [chateaudeslumieres] met spiegels die het licht leiden, [bastionboule] met zijn kanon dat forten omverschiet. Al op Android, binnenkort op iPhone: [rouagesenchantes] en [tailleurdenuages]."),
        ("Puzzels", "[tableauxensorceles]: 50 schilderijen om te leggen als legpuzzel of schuifpuzzel, zonder advertenties."),
        ("Kruiswoordpuzzels en raadsels", "[royaumedesmotscroises] om kruiswoordpuzzels op te lossen en een middeleeuws dorp te bouwen, [royaumedesenigmes] om symbolen te combineren en eindbazen te verslaan."),
        ("Arcade- en actiespellen", "[cocoboum] om bellen te laten knallen in duels, [caligulavsgladiators] om te vechten in de arena, [serpentdesrunes], een slangenspel met een draak, en [petitdragon], een handgeschilderd platformspel."),
        ("Welzijn", "[mieuxchaquejour], een app met yoga en voeding om elke dag een beetje vooruit te gaan."),
    ],
    play=("Speel in de browser", "Zes spellen kun je gratis direct in de browser spelen, op de computer of de telefoon, zonder iets te installeren: " + PLAYABLE + " en [rouagesenchantes]. [jouer]", "Nu spelen in de browser"),
    faq=[
        ("Zijn de spellen van Conte Games Studio gratis?", "Ja. Alle spellen en apps van de studio zijn gratis te downloaden."),
        ("Op welke telefoons kan ik spelen?", "De spellen verschijnen voor iPhone en iPad in de App Store, en de meeste ook voor Android in Google Play. De knoppen van elk spel brengen je meteen naar de juiste winkel."),
        ("Moet ik iets installeren om te spelen?", "Niet per se: zes spellen speel je direct in de browser op contegames.com/jouer/. De andere download je gratis in de App Store of Google Play."),
        ("Wie maakt deze spellen?", "Conte Games Studio, een onafhankelijke studio die Anthony oprichtte in Saint-Chamond, Frankrijk. Je kunt schrijven naar contegamesstudio@gmail.com."),
    ],
)

T3["az"] = dict(
    title="Conte Games Studio | iPhone və Android üçün pulsuz oyunlar: bulud oyunu, ilan oyunu, tapmacalar",
    desc="iPhone və Android üçün pulsuz mobil oyunlar: başsındıran oyunlar, pazllar, krossvordlar, tapmacalar, arkada oyunları və brauzerdə oynanan oyunlar. Əl ilə çəkilmiş üslubda müstəqil fransız studiyası.",
    h2="iPhone və Android üçün pulsuz oyunlar",
    intro="Conte Games Studio Fransanın Sen-Şamon şəhərində yerləşən müstəqil oyun studiyasıdır. Studiya əjdahalar, qalalar və sehrlə dolu, əl ilə çəkilmiş dünyalarda pulsuz mobil oyunlar yaradır: başsındıran oyunlar, pazllar, söz oyunları, tapmacalar, arkada oyunları və sağlamlıq tətbiqi. Hər oyunun videosu və yükləmə linkləri olan öz səhifəsi var.",
    cats=[
        ("Başsındıran və məntiq oyunları", "[sauvequifleche] — hər oxu taxtadan çıxarmaq lazımdır, [gnomedescavernes] və onun dəmir yolu əqrəbləri, [royaumedesrunes] və düşən runa blokları, [chateaudeslumieres] və işığı yönəldən güzgüləri, [bastionboule] və qalaları uçuran topu. Artıq Android-də, tezliklə iPhone-da: [rouagesenchantes] və [tailleurdenuages] (bulud oyunu)."),
        ("Pazllar", "[tableauxensorceles]: klassik və ya sürüşən pazl kimi yığılan 50 tablo, reklamsız."),
        ("Krossvordlar və tapmacalar", "[royaumedesmotscroises] — krossvord həll edib orta əsr kəndi qurmaq, [royaumedesenigmes] — simvolları uyğunlaşdırıb bossları məğlub etmək."),
        ("Arkada və aksiyon oyunları", "[cocoboum] — dueldə qabarcıqları partlatmaq, [caligulavsgladiators] — arenada döyüşmək, [serpentdesrunes] — əjdaha ilə ilan oyunu, və [petitdragon] — əl ilə çəkilmiş platforma oyunu."),
        ("Sağlamlıq", "[mieuxchaquejour] — hər gün bir az irəliləmək üçün yoqa və qidalanma tətbiqi."),
    ],
    play=("Brauzerdə oynayın", "Altı oyunu kompüterdə və ya telefonda, heç nə quraşdırmadan, birbaşa brauzerdə pulsuz oynamaq olar: " + PLAYABLE + " və [rouagesenchantes]. [jouer]", "İndi brauzerdə oyna"),
    faq=[
        ("Conte Games Studio oyunları pulsuzdur?", "Bəli. Studiyanın bütün oyun və tətbiqlərini pulsuz yükləmək olar."),
        ("Hansı telefonlarda oynamaq olar?", "Oyunlar App Store vasitəsilə iPhone və iPad üçün çıxır, əksəriyyəti Google Play vasitəsilə Android-də də var. Hər oyunun düymələri birbaşa lazımi mağazaya aparır."),
        ("Oynamaq üçün nəsə quraşdırmaq lazımdır?", "Mütləq deyil: altı oyunu contegames.com/jouer/ səhifəsində birbaşa brauzerdə oynamaq olar. Qalanlarını App Store və ya Google Play-dən pulsuz yükləyin."),
        ("Bu oyunları kim yaradır?", "Conte Games Studio — Anthony tərəfindən Fransanın Sen-Şamon şəhərində qurulmuş müstəqil studiya. contegamesstudio@gmail.com ünvanına yaza bilərsiniz."),
    ],
)

T3["mn"] = dict(
    title="Conte Games Studio | iPhone, Android-д зориулсан үнэгүй мобайл тоглоом: оньсого, пазл, кроссворд",
    desc="iPhone, Android-д зориулсан үнэгүй мобайл тоглоомууд: оньсого, пазл, кроссворд, тааврууд, аркад тоглоом болон хөтөч дээр шууд тоглох тоглоомууд. Гараар зурсан хэв маягтай Францын бие даасан студи.",
    h2="iPhone, Android-д зориулсан үнэгүй тоглоомууд",
    intro="Conte Games Studio бол Францын Сен-Шамон хотод байдаг бие даасан тоглоомын студи юм. Луу, шилтгээн, ид шидээр дүүрэн, гараар зурсан ертөнцтэй үнэгүй мобайл тоглоом бүтээдэг: оюун ухааны оньсого, пазл, үгийн тоглоом, таавар, аркад тоглоом болон эрүүл мэндийн апп. Тоглоом бүр видео, татах холбоостой өөрийн хуудастай.",
    cats=[
        ("Оньсого ба логик тоглоом", "[sauvequifleche] — сум бүрийг самбараас гаргах, [gnomedescavernes] ба түүний төмөр замын сэлгүүр, [royaumedesrunes] ба унаж буй руны блокууд, [chateaudeslumieres] ба гэрлийг чиглүүлэх толь, [bastionboule] ба цайзуудыг нураах их буу. Android-д аль хэдийн гарсан, удахгүй iPhone-д: [rouagesenchantes], [tailleurdenuages]."),
        ("Пазл", "[tableauxensorceles]: энгийн эсвэл гулсдаг пазл хэлбэрээр угсрах 50 зураг, зар сурталчилгаагүй."),
        ("Кроссворд ба таавар", "[royaumedesmotscroises] — кроссворд тайлж, дундад зууны тосгон барих, [royaumedesenigmes] — тэмдэгтүүдийг тааруулж, боссуудыг ялах."),
        ("Аркад ба тулаант тоглоом", "[cocoboum] — тулаанд бөмбөлөг хагалах, [caligulavsgladiators] — талбайд тулалдах, [serpentdesrunes] — лууны оролцоотой могойн тоглоом, [petitdragon] — гараар зурсан платформ тоглоом."),
        ("Эрүүл мэнд", "[mieuxchaquejour] — өдөр бүр бага багаар ахих йог, хоол тэжээлийн апп."),
    ],
    play=("Хөтөч дээр тоглох", "Зургаан тоглоомыг компьютер эсвэл утсан дээр юу ч суулгалгүйгээр хөтөч дээр шууд үнэгүй тоглож болно: " + PLAYABLE + ", [rouagesenchantes]. [jouer]", "Одоо хөтөч дээр тоглох"),
    faq=[
        ("Conte Games Studio-ийн тоглоомууд үнэгүй юу?", "Тийм. Студийн бүх тоглоом, аппыг үнэгүй татаж авах боломжтой."),
        ("Ямар утсан дээр тоглож болох вэ?", "Тоглоомууд App Store-оор iPhone, iPad-д гардаг бөгөөд ихэнх нь Google Play-ээр Android-д бас бий. Тоглоом бүрийн товч таныг шууд зөв дэлгүүр рүү хүргэнэ."),
        ("Тоглохын тулд юм суулгах шаардлагатай юу?", "Заавал биш: зургаан тоглоомыг contegames.com/jouer/ хуудсанд хөтөч дээр шууд тоглож болно. Бусдыг App Store эсвэл Google Play-ээс үнэгүй татаж аваарай."),
        ("Эдгээр тоглоомыг хэн бүтээдэг вэ?", "Францын Сен-Шамон хотод Anthony-ийн үүсгэн байгуулсан бие даасан студи Conte Games Studio. contegamesstudio@gmail.com хаягаар бичээрэй."),
    ],
)

T3["pl"] = dict(
    title="Conte Games Studio | Darmowe gry na iPhone'a i Androida: łamigłówki, puzzle, krzyżówki",
    desc="Darmowe gry mobilne na iPhone'a i Androida: łamigłówki, puzzle, krzyżówki, zagadki, gry zręcznościowe i gry, w które można grać w przeglądarce, od niezależnego francuskiego studia o ręcznie malowanym stylu.",
    h2="Darmowe gry na iPhone'a i Androida",
    intro="Conte Games Studio to niezależne studio gier z Saint-Chamond we Francji. Tworzy darmowe gry mobilne w ręcznie malowanych światach pełnych smoków, zamków i magii: łamigłówki, puzzle, gry słowne, zagadki, gry zręcznościowe i aplikację o zdrowiu. Każda gra ma własną stronę z filmem i linkami do pobrania.",
    cats=[
        ("Gry logiczne i łamigłówki", "[sauvequifleche], w której trzeba usunąć każdą strzałkę z planszy, [gnomedescavernes] ze zwrotnicami kolejowymi, [royaumedesrunes] ze spadającymi blokami run, [chateaudeslumieres] z lustrami, które prowadzą światło, [bastionboule] z armatą, która burzy forty. Już na Androidzie, wkrótce na iPhone'a: [rouagesenchantes] i [tailleurdenuages]."),
        ("Puzzle", "[tableauxensorceles]: 50 obrazów do ułożenia jako klasyczne puzzle lub układanka przesuwna, bez reklam."),
        ("Krzyżówki i zagadki", "[royaumedesmotscroises], aby rozwiązywać krzyżówki i budować średniowieczną wioskę, [royaumedesenigmes], aby łączyć symbole i pokonywać bossów."),
        ("Gry zręcznościowe i akcji", "[cocoboum], aby rozbijać bańki w pojedynkach, [caligulavsgladiators], aby walczyć na arenie, [serpentdesrunes], gra w węża ze smokiem, oraz [petitdragon], ręcznie malowana gra platformowa."),
        ("Zdrowie", "[mieuxchaquejour], aplikacja z jogą i odżywianiem, by każdego dnia być trochę lepszym."),
    ],
    play=("Graj w przeglądarce", "W sześć gier można grać za darmo prosto w przeglądarce, na komputerze lub telefonie, bez instalowania czegokolwiek: " + PLAYABLE + " i [rouagesenchantes]. [jouer]", "Zagraj teraz w przeglądarce"),
    faq=[
        ("Czy gry Conte Games Studio są darmowe?", "Tak. Wszystkie gry i aplikacje studia można pobrać za darmo."),
        ("Na jakich telefonach można grać?", "Gry ukazują się na iPhone'a i iPada w App Store, a większość także na Androida w Google Play. Przyciski każdej gry prowadzą prosto do właściwego sklepu."),
        ("Czy trzeba coś instalować, żeby zagrać?", "Niekoniecznie: w sześć gier można grać prosto w przeglądarce na contegames.com/jouer/. Pozostałe pobierzesz za darmo z App Store lub Google Play."),
        ("Kto tworzy te gry?", "Conte Games Studio, niezależne studio założone przez Anthony'ego w Saint-Chamond we Francji. Możesz napisać na contegamesstudio@gmail.com."),
    ],
)

T3["hu"] = dict(
    title="Conte Games Studio | Ingyenes játékok iPhone-ra és Androidra: kirakók, fejtörők",
    desc="Ingyenes mobiljátékok iPhone-ra és Androidra: logikai játékok, kirakók, keresztrejtvények, találós kérdések, ügyességi játékok és böngészőben játszható játékok egy kézzel festett stílusú, független francia stúdiótól.",
    h2="Ingyenes játékok iPhone-ra és Androidra",
    intro="A Conte Games Studio független játékstúdió a franciaországi Saint-Chamond-ban. Ingyenes mobiljátékokat készít kézzel festett világokban, tele sárkányokkal, kastélyokkal és varázslattal: logikai játékokat, kirakókat, szójátékokat, találós kérdéseket, ügyességi játékokat és egy egészségügyi alkalmazást. Minden játéknak saját oldala van videóval és letöltési linkekkel.",
    cats=[
        ("Logikai játékok és fejtörők", "[sauvequifleche], amelyben minden nyilat le kell juttatni a tábláról, [gnomedescavernes] a vasúti váltóival, [royaumedesrunes] a hulló rúnablokkokkal, [chateaudeslumieres] a fényt terelő tükrökkel, [bastionboule] az erődöket ledöntő ágyúval. Már Androidon, hamarosan iPhone-on: [rouagesenchantes] és [tailleurdenuages]."),
        ("Kirakók", "[tableauxensorceles]: 50 festmény, amelyet hagyományos vagy tologatós kirakóként rakhatsz ki, reklámok nélkül."),
        ("Keresztrejtvények és találós kérdések", "[royaumedesmotscroises], hogy keresztrejtvényeket fejts meg és középkori falut építs, [royaumedesenigmes], hogy jeleket párosíts és legyőzd a főellenségeket."),
        ("Ügyességi és akciójátékok", "[cocoboum] a buborékpukkasztó párbajokhoz, [caligulavsgladiators] az arénai harcokhoz, [serpentdesrunes], egy kígyós játék sárkánnyal, és [petitdragon], egy kézzel festett platformjáték."),
        ("Egészség", "[mieuxchaquejour], jóga- és táplálkozási alkalmazás, hogy minden nap egy kicsit jobb legyél."),
    ],
    play=("Játssz a böngészőben", "Hat játékkal ingyen játszhatsz közvetlenül a böngészőben, számítógépen vagy telefonon, telepítés nélkül: " + PLAYABLE + " és [rouagesenchantes]. [jouer]", "Játék most a böngészőben"),
    faq=[
        ("Ingyenesek a Conte Games Studio játékai?", "Igen. A stúdió minden játéka és alkalmazása ingyen letölthető."),
        ("Milyen telefonokon lehet játszani?", "A játékok iPhone-ra és iPadre jelennek meg az App Store-ban, és a legtöbb Androidra is elérhető a Google Playen. Minden játék gombjai egyenesen a megfelelő áruházba visznek."),
        ("Kell telepíteni valamit a játékhoz?", "Nem feltétlenül: hat játékkal közvetlenül a böngészőben játszhatsz a contegames.com/jouer/ oldalon. A többit ingyen töltheted le az App Store-ból vagy a Google Playről."),
        ("Ki készíti ezeket a játékokat?", "A Conte Games Studio, egy független stúdió, amelyet Anthony alapított a franciaországi Saint-Chamond-ban. Írhatsz a contegamesstudio@gmail.com címre."),
    ],
)

T3["zh-tw"] = dict(
    title="Conte Games Studio | iPhone 與 Android 免費遊戲：益智解謎、拼圖、填字遊戲",
    desc="iPhone 與 Android 免費手機遊戲：益智解謎、拼圖、填字遊戲、猜謎、街機遊戲，還有可直接在瀏覽器玩的網頁遊戲，來自一間手繪風格的法國獨立工作室。",
    h2="iPhone 與 Android 免費遊戲",
    intro="Conte Games Studio 是位於法國聖沙蒙的獨立遊戲工作室，在充滿巨龍、城堡與魔法的手繪世界裡製作免費手機遊戲：益智解謎、拼圖、文字遊戲、猜謎、街機遊戲，以及一款健康應用程式。每款遊戲都有自己的頁面，附影片與下載連結。",
    cats=[
        ("益智解謎", "[sauvequifleche]：讓每支箭頭離開棋盤；[gnomedescavernes]：切換軌道道岔；[royaumedesrunes]：排列落下的符文方塊；[chateaudeslumieres]：轉動鏡子引導光線；[bastionboule]：用大砲擊倒堡壘。已在 Android 上架、即將登上 iPhone：[rouagesenchantes]、[tailleurdenuages]。"),
        ("拼圖", "[tableauxensorceles]：50 幅畫作，可用一般拼圖或滑塊拼圖完成，沒有廣告。"),
        ("填字與猜謎", "[royaumedesmotscroises]：解開填字遊戲並建造中世紀村莊；[royaumedesenigmes]：配對符號並打敗頭目。"),
        ("街機與動作", "[cocoboum]：在對戰中戳破泡泡；[caligulavsgladiators]：在競技場戰鬥；[serpentdesrunes]：由巨龍主演的貪食蛇遊戲；[petitdragon]：手繪平台遊戲。"),
        ("健康", "[mieuxchaquejour]：瑜伽與營養應用程式，每天進步一點點。"),
    ],
    play=("在瀏覽器中玩", "六款遊戲可在電腦或手機的瀏覽器中直接免費遊玩，不必安裝任何東西：" + PLAYABLE.replace(", ", "、") + "、[rouagesenchantes]。[jouer]", "立即在瀏覽器中玩"),
    faq=[
        ("Conte Games Studio 的遊戲免費嗎？", "是的。工作室的所有遊戲與應用程式都可以免費下載。"),
        ("可以在哪些手機上玩？", "遊戲在 App Store 推出 iPhone 與 iPad 版，大多數也在 Google Play 推出 Android 版。每款遊戲的按鈕會直接帶你前往正確的商店。"),
        ("需要安裝什麼才能玩嗎？", "不一定：六款遊戲可在 contegames.com/jouer/ 直接用瀏覽器遊玩。其他遊戲可從 App Store 或 Google Play 免費下載。"),
        ("這些遊戲是誰做的？", "Conte Games Studio，由 Anthony 在法國聖沙蒙創立的獨立工作室。歡迎寫信至 contegamesstudio@gmail.com。"),
    ],
)

T3["hi"] = dict(
    title="Conte Games Studio | iPhone और Android के लिए फ्री गेम: पज़ल, दिमागी खेल, क्रॉसवर्ड",
    desc="iPhone और Android के लिए फ्री मोबाइल गेम: पज़ल गेम, दिमागी खेल, क्रॉसवर्ड, पहेलियाँ, आर्केड गेम और ब्राउज़र में खेले जाने वाले गेम, हाथ से पेंट की गई शैली वाले एक स्वतंत्र फ्रेंच स्टूडियो से।",
    h2="iPhone और Android के लिए फ्री गेम",
    intro="Conte Games Studio फ्रांस के सेंट-शामों शहर का एक स्वतंत्र गेम स्टूडियो है। यह ड्रैगन, किलों और जादू से भरी, हाथ से पेंट की गई दुनिया वाले फ्री मोबाइल गेम बनाता है: दिमागी पहेलियाँ, पज़ल, शब्दों के खेल, पहेलियाँ, आर्केड गेम और सेहत के लिए एक ऐप। हर गेम का अपना पेज है, जिसमें वीडियो और डाउनलोड लिंक हैं।",
    cats=[
        ("पज़ल और दिमागी खेल", "[sauvequifleche], जिसमें हर तीर को बोर्ड से बाहर निकालना है, [gnomedescavernes] और उसके रेल के कांटे, [royaumedesrunes] और उसके गिरते रून ब्लॉक, [chateaudeslumieres] और रोशनी को राह दिखाते आईने, [bastionboule] और किले गिराने वाली तोप। Android पर उपलब्ध, जल्द ही iPhone पर: [rouagesenchantes] और [tailleurdenuages]।"),
        ("जिगसॉ पज़ल", "[tableauxensorceles]: 50 चित्र, जिन्हें सामान्य या स्लाइडिंग पज़ल की तरह जोड़ना है, बिना विज्ञापन के।"),
        ("क्रॉसवर्ड और पहेलियाँ", "क्रॉसवर्ड हल करके मध्ययुगीन गाँव बसाने के लिए [royaumedesmotscroises], और चिह्न मिलाकर बॉस को हराने के लिए [royaumedesenigmes]।"),
        ("आर्केड और एक्शन गेम", "मुकाबलों में बुलबुले फोड़ने के लिए [cocoboum], अखाड़े में लड़ने के लिए [caligulavsgladiators], ड्रैगन वाला साँप का गेम [serpentdesrunes], और हाथ से पेंट किया गया प्लेटफ़ॉर्म गेम [petitdragon]।"),
        ("सेहत", "[mieuxchaquejour], योग और पोषण का ऐप, ताकि हर दिन थोड़ा बेहतर बन सकें।"),
    ],
    play=("ब्राउज़र में खेलें", "छह गेम कंप्यूटर या फ़ोन के ब्राउज़र में, बिना कुछ इंस्टॉल किए, सीधे फ्री में खेले जा सकते हैं: " + PLAYABLE + " और [rouagesenchantes]। [jouer]", "अभी ब्राउज़र में खेलें"),
    faq=[
        ("क्या Conte Games Studio के गेम फ्री हैं?", "हाँ। स्टूडियो के सभी गेम और ऐप फ्री में डाउनलोड किए जा सकते हैं।"),
        ("किन फ़ोन पर खेल सकते हैं?", "गेम App Store पर iPhone और iPad के लिए आते हैं, और ज़्यादातर Google Play पर Android के लिए भी हैं। हर गेम के बटन आपको सीधे सही स्टोर पर ले जाते हैं।"),
        ("क्या खेलने के लिए कुछ इंस्टॉल करना ज़रूरी है?", "ज़रूरी नहीं: छह गेम contegames.com/jouer/ पर सीधे ब्राउज़र में खेले जा सकते हैं। बाकी गेम App Store या Google Play से फ्री में डाउनलोड करें।"),
        ("ये गेम कौन बनाता है?", "Conte Games Studio, फ्रांस के सेंट-शामों में Anthony द्वारा शुरू किया गया एक स्वतंत्र स्टूडियो। आप contegamesstudio@gmail.com पर लिख सकते हैं।"),
    ],
)

T3["ro"] = dict(
    title="Conte Games Studio | Jocuri gratuite pentru iPhone și Android: puzzle, logică, cuvinte",
    desc="Jocuri mobile gratuite pentru iPhone și Android: jocuri puzzle, jocuri de logică, cuvinte încrucișate, ghicitori, jocuri arcade și jocuri care se joacă în browser, de la un studio francez independent cu stil pictat de mână.",
    h2="Jocuri gratuite pentru iPhone și Android",
    intro="Conte Games Studio este un studio independent de jocuri din Saint-Chamond, Franța. Creează jocuri mobile gratuite în lumi pictate de mână, pline de dragoni, castele și magie: jocuri de logică, puzzle-uri, jocuri de cuvinte, ghicitori, jocuri arcade și o aplicație pentru sănătate. Fiecare joc are propria pagină, cu un videoclip și linkuri de descărcare.",
    cats=[
        ("Jocuri de logică și puzzle", "[sauvequifleche], în care scoți fiecare săgeată de pe tablă, [gnomedescavernes] cu macazurile sale de cale ferată, [royaumedesrunes] cu blocurile de rune care cad, [chateaudeslumieres] cu oglinzile care ghidează lumina, [bastionboule] cu tunul care dărâmă fortărețe. Deja pe Android, în curând pe iPhone: [rouagesenchantes] și [tailleurdenuages]."),
        ("Puzzle-uri", "[tableauxensorceles]: 50 de tablouri de reconstituit ca puzzle clasic sau puzzle glisant, fără reclame."),
        ("Cuvinte încrucișate și ghicitori", "[royaumedesmotscroises] pentru a rezolva cuvinte încrucișate și a construi un sat medieval, [royaumedesenigmes] pentru a potrivi simboluri și a învinge șefii."),
        ("Jocuri arcade și de acțiune", "[cocoboum] pentru a sparge baloane în dueluri, [caligulavsgladiators] pentru a lupta în arenă, [serpentdesrunes], un joc cu șarpele cu un dragon, și [petitdragon], un joc de platformă pictat de mână."),
        ("Sănătate", "[mieuxchaquejour], o aplicație de yoga și nutriție pentru a progresa puțin în fiecare zi."),
    ],
    play=("Joacă în browser", "Șase jocuri se pot juca gratuit direct în browser, pe calculator sau pe telefon, fără să instalezi nimic: " + PLAYABLE + " și [rouagesenchantes]. [jouer]", "Joacă acum în browser"),
    faq=[
        ("Jocurile Conte Games Studio sunt gratuite?", "Da. Toate jocurile și aplicațiile studioului se descarcă gratuit."),
        ("Pe ce telefoane se poate juca?", "Jocurile apar pentru iPhone și iPad în App Store, iar cele mai multe și pentru Android în Google Play. Butoanele fiecărui joc te duc direct la magazinul potrivit."),
        ("Trebuie să instalez ceva ca să joc?", "Nu neapărat: șase jocuri se joacă direct în browser pe contegames.com/jouer/. Pe celelalte le descarci gratuit din App Store sau Google Play."),
        ("Cine creează aceste jocuri?", "Conte Games Studio, un studio independent fondat de Anthony în Saint-Chamond, Franța. Poți scrie la contegamesstudio@gmail.com."),
    ],
)
