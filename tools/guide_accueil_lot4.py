"""Home guide texts, batch 4 (22/12/2026): the next 10 languages by Google
impressions without a guide yet (Search Console 24/11 -> 22/12): fa, mg, sn,
ky, pt, haw, da, vi, th, id. Same structure as batches 2 and 3, with the games
released since then (December games: racing, sport, board games, match-3...).
Imported by guide_accueil.py.
"""

PLAYABLE = "[serpentdesrunes], [tailleurdenuages], [royaumedesrunes], [gnomedescavernes], [chateaudeslumieres]"

# Page names of the games added after batch 3 (same French names as the home cards).
NAMES4 = {
    "effetdomino": "L’Effet Domino", "jardinsdecristal": "Les Jardins de Cristal",
    "cirquedudernierfil": "Le Cirque du Dernier Fil", "colonnesdolympe": "Les Colonnes d’Olympe",
    "aeropistils": "AéroPistils", "ninoskate": "Nino Skate",
    "dominoclubriviera": "Domino Club – Riviera 1962", "grimoiredestroislunes": "Le Grimoire des Trois Lunes",
    "minigrandprix": "Mini Grand Prix", "mangafoot": "Manga Foot", "rouelibrebmx": "Roue Libre BMX",
    "billedevasion": "Bille d’Évasion", "legrandhotel": "Le Grand Hôtel",
    "atelieralchimiste": "L’Atelier de l’Alchimiste",
}

T4 = {}

T4["fa"] = dict(
    title="Conte Games Studio | بازی‌های رایگان آیفون و اندروید: پازل، فکری، جدول کلمات",
    desc="بازی‌های موبایل رایگان برای آیفون و اندروید: پازل و بازی فکری، جدول کلمات، معما، بازی‌های اکشن و مسابقه‌ای و بازی‌هایی که در مرورگر اجرا می‌شوند، از یک استودیوی مستقل فرانسوی با سبک نقاشی‌شده با دست.",
    h2="بازی‌های رایگان برای آیفون و اندروید",
    intro="Conte Games Studio یک استودیوی مستقل بازی‌سازی در شهر سن‌شامون فرانسه است. این استودیو بازی‌های موبایل رایگان در دنیاهایی نقاشی‌شده با دست می‌سازد، پر از اژدها، قلعه و جادو: بازی‌های فکری، پازل، جدول کلمات، معما، بازی‌های اکشن، مسابقه و ورزش، بازی‌های رومیزی و یک اپلیکیشن سلامتی. هر بازی صفحهٔ خودش را با ویدیو و لینک‌های دانلود دارد.",
    cats=[
        ("بازی‌های فکری و منطقی", "[sauvequifleche] برای بیرون آوردن همهٔ پیکان‌ها از صفحه، [gnomedescavernes] و سوزن‌بان‌های ریلش، [royaumedesrunes] و بلوک‌های رونی که فرو می‌ریزند، [chateaudeslumieres] و آینه‌هایی که نور را هدایت می‌کنند، [rouagesenchantes] و چرخ‌دنده‌هایش، [effetdomino] و واکنش‌های زنجیره‌ای‌اش، و [atelieralchimiste] برای جدا کردن معجون‌ها. در اندروید موجود و به‌زودی در آیفون: [tailleurdenuages]."),
        ("پازل و بازی جورچین سه‌تایی", "[tableauxensorceles]: ‏50 تابلو برای چیدن به‌صورت پازل کلاسیک یا پازل کشویی، بدون تبلیغ؛ و [jardinsdecristal]، بازی جورچین سه‌تایی برای بازسازی باغ‌های جادویی."),
        ("جدول کلمات، معما و حافظه", "[royaumedesmotscroises] برای حل جدول کلمات و ساختن یک روستای قرون وسطایی، [royaumedesenigmes] برای جفت کردن نمادها و شکست دادن غول‌ها، [grimoiredestroislunes]، یک بازی حافظهٔ جادویی، و [colonnesdolympe] برای به خاطر سپردن نقشهٔ معبد و ساختن دوبارهٔ ستون‌ها."),
        ("بازی‌های اکشن و آرکید", "[cocoboum] برای ترکاندن حباب‌ها در دوئل، [caligulavsgladiators] برای مبارزه در میدان، [serpentdesrunes]، بازی مار با یک اژدها، [petitdragon]، بازی سکویی نقاشی‌شده با دست، [bastionboule] و توپش که قلعه‌ها را فرو می‌ریزد، و [aeropistils] برای پرواز با هواپیما و نبرد با غول‌های مکانیکی."),
        ("مسابقه، ورزش و مهارت", "[minigrandprix] برای مسابقه با ماشین‌های کوچک، [ninoskate] برای مسابقهٔ اسکیت‌بورد، [mangafoot] برای فوتبال به سبک مانگا، [rouelibrebmx] برای حرکات نمایشی با دوچرخهٔ BMX، [cirquedudernierfil] برای بندبازی روی تاب سیرک، و [billedevasion] برای هدایت یک گوی فلزی در هزارتو."),
        ("بازی‌های رومیزی", "[dominoclubriviera] برای بازی دومینو روی تراسی در ریویرای سال ۱۹۶۲، و [legrandhotel] برای شطرنج و دامه به‌صورت سه‌بعدی."),
        ("سلامتی", "[mieuxchaquejour]، اپلیکیشن یوگا و تغذیه برای اینکه هر روز کمی بهتر شوید."),
    ],
    play=("بازی در مرورگر", "شش بازی را می‌توان رایگان و مستقیم در مرورگر، روی کامپیوتر یا گوشی، بدون نصب چیزی بازی کرد: [serpentdesrunes]، [tailleurdenuages]، [royaumedesrunes]، [gnomedescavernes]، [chateaudeslumieres] و [rouagesenchantes]. [jouer]", "همین حالا در مرورگر بازی کنید"),
    faq=[
        ("آیا بازی‌های Conte Games Studio رایگان هستند؟", "بله. همهٔ بازی‌ها و اپلیکیشن‌های این استودیو را می‌توان رایگان دانلود کرد."),
        ("روی کدام گوشی‌ها می‌توان بازی کرد؟", "بازی‌ها برای آیفون و آیپد در App Store منتشر می‌شوند و بیشترشان برای اندروید هم در Google Play هستند. دکمه‌های هر بازی شما را مستقیم به فروشگاه مناسب می‌برند."),
        ("برای بازی کردن باید چیزی نصب کنم؟", "نه لزوماً: شش بازی را می‌توان مستقیم در مرورگر در contegames.com/jouer/ بازی کرد. بقیه را رایگان از App Store یا Google Play دانلود کنید."),
        ("چه کسی این بازی‌ها را می‌سازد؟", "Conte Games Studio، استودیویی مستقل که Anthony در سن‌شامون فرانسه راه‌اندازی کرده است. می‌توانید به contegamesstudio@gmail.com بنویسید."),
    ],
)

T4["da"] = dict(
    title="Conte Games Studio | Gratis spil til iPhone og Android: puslespil, hjernevrid, krydsord",
    desc="Gratis mobilspil til iPhone og Android: puslespil, hjernevrid, krydsord, gåder, arkadespil, racerspil og spil, du kan spille i browseren, fra et uafhængigt fransk studie med håndmalet stil.",
    h2="Gratis spil til iPhone og Android",
    intro="Conte Games Studio er et uafhængigt spilstudie i Saint-Chamond i Frankrig. Studiet laver gratis mobilspil i håndmalede verdener fulde af drager, slotte og magi: hjernevrid, puslespil, krydsord, gåder, actionspil, racer- og sportsspil, brætspil og en app til velvære. Hvert spil har sin egen side med video og downloadlinks.",
    cats=[
        ("Hjernevrid og logikspil", "[sauvequifleche], hvor du skal få hver pil af brættet, [gnomedescavernes] med sine sporskifter, [royaumedesrunes] med faldende runeblokke, [chateaudeslumieres] med spejle, der leder lyset, [rouagesenchantes] med sine tandhjul, [effetdomino] med sine kædereaktioner og [atelieralchimiste], hvor du sorterer eliksirer. Allerede på Android, snart på iPhone: [tailleurdenuages]."),
        ("Puslespil og match-3", "[tableauxensorceles]: 50 malerier, der skal lægges som klassisk puslespil eller skydepuslespil, uden reklamer, og [jardinsdecristal], et match-3-spil, hvor du genskaber fortryllede haver."),
        ("Krydsord, gåder og hukommelse", "[royaumedesmotscroises] til at løse krydsord og bygge en middelalderlandsby, [royaumedesenigmes] til at matche symboler og besejre bosser, [grimoiredestroislunes], et magisk hukommelsesspil, og [colonnesdolympe], hvor du husker templets plan og genopbygger søjlerne."),
        ("Arkade- og actionspil", "[cocoboum] til at sprænge bobler i dueller, [caligulavsgladiators] til kampe i arenaen, [serpentdesrunes], et slangespil med en drage, [petitdragon], et håndmalet platformspil, [bastionboule] med sin kanon, der vælter fæstninger, og [aeropistils], hvor du flyver mod kæmpe mekaniske bosser."),
        ("Racer-, sports- og færdighedsspil", "[minigrandprix] til race med små biler, [ninoskate] til skateboardræs, [mangafoot] til fodbold i mangastil, [rouelibrebmx] til BMX-tricks, [cirquedudernierfil] til luftakrobatik på trapez og [billedevasion], hvor du styrer en stålkugle gennem labyrinter."),
        ("Brætspil", "[dominoclubriviera] til domino på en terrasse på Rivieraen i 1962 og [legrandhotel] til skak og dam i 3D."),
        ("Velvære", "[mieuxchaquejour], en app med yoga og kost, så du bliver lidt bedre hver dag."),
    ],
    play=("Spil i browseren", "Seks spil kan spilles gratis direkte i browseren, på computer eller mobil, uden at installere noget: " + PLAYABLE + " og [rouagesenchantes]. [jouer]", "Spil nu i browseren"),
    faq=[
        ("Er spillene fra Conte Games Studio gratis?", "Ja. Alle studiets spil og apps kan downloades gratis."),
        ("Hvilke telefoner kan jeg spille på?", "Spillene udkommer til iPhone og iPad i App Store, og de fleste findes også til Android i Google Play. Knapperne ved hvert spil fører direkte til den rigtige butik."),
        ("Skal jeg installere noget for at spille?", "Ikke nødvendigvis: seks spil kan spilles direkte i browseren på contegames.com/jouer/. De andre downloader du gratis fra App Store eller Google Play."),
        ("Hvem laver spillene?", "Conte Games Studio, et uafhængigt studie, som Anthony har grundlagt i Saint-Chamond i Frankrig. Du kan skrive til contegamesstudio@gmail.com."),
    ],
)

T4["pt"] = dict(
    title="Conte Games Studio | Jogos grátis para iPhone e Android: puzzles, raciocínio, palavras cruzadas",
    desc="Jogos móveis grátis para iPhone e Android: puzzles, jogos de raciocínio, palavras cruzadas, enigmas, jogos de arcada, corridas e jogos para jogar no browser, de um estúdio francês independente com estilo pintado à mão.",
    h2="Jogos grátis para iPhone e Android",
    intro="O Conte Games Studio é um estúdio de jogos independente em Saint-Chamond, França. Cria jogos móveis grátis em mundos pintados à mão, cheios de dragões, castelos e magia: jogos de raciocínio, puzzles, palavras cruzadas, enigmas, jogos de ação, corridas e desporto, jogos de tabuleiro e uma aplicação de bem-estar. Cada jogo tem a sua página, com um vídeo e as ligações para descarregar.",
    cats=[
        ("Jogos de raciocínio e lógica", "[sauvequifleche], em que tens de tirar cada seta do tabuleiro, [gnomedescavernes] e as suas agulhas ferroviárias, [royaumedesrunes] e os seus blocos de runas que caem, [chateaudeslumieres] e os espelhos que guiam a luz, [rouagesenchantes] e as suas engrenagens, [effetdomino] e as suas reações em cadeia, e [atelieralchimiste] para separar poções. Já no Android, em breve no iPhone: [tailleurdenuages]."),
        ("Puzzles e jogos de combinar 3", "[tableauxensorceles]: 50 quadros para montar como puzzle clássico ou puzzle deslizante, sem publicidade, e [jardinsdecristal], um jogo de combinar 3 para restaurar jardins encantados."),
        ("Palavras cruzadas, enigmas e memória", "[royaumedesmotscroises] para resolver palavras cruzadas e construir uma aldeia medieval, [royaumedesenigmes] para juntar símbolos e derrotar chefes, [grimoiredestroislunes], um jogo de memória mágico, e [colonnesdolympe] para memorizar a planta do templo e reconstruir as colunas."),
        ("Arcada e ação", "[cocoboum] para rebentar bolhas em duelos, [caligulavsgladiators] para combater na arena, [serpentdesrunes], um jogo da cobra com um dragão, [petitdragon], um jogo de plataformas pintado à mão, [bastionboule] e o seu canhão que derruba fortes, e [aeropistils] para pilotar um avião contra chefes mecânicos gigantes."),
        ("Corridas, desporto e destreza", "[minigrandprix] para corridas de carrinhos, [ninoskate] para corridas de skate, [mangafoot] para futebol ao estilo manga, [rouelibrebmx] para manobras de BMX, [cirquedudernierfil] para acrobacias no trapézio e [billedevasion] para guiar uma bola de aço por labirintos."),
        ("Jogos de tabuleiro", "[dominoclubriviera] para jogar dominó numa esplanada da Riviera em 1962 e [legrandhotel] para xadrez e damas em 3D."),
        ("Bem-estar", "[mieuxchaquejour], uma aplicação de ioga e nutrição para melhorar um pouco todos os dias."),
    ],
    play=("Jogar no browser", "Seis jogos podem ser jogados grátis diretamente no browser, no computador ou no telemóvel, sem instalar nada: " + PLAYABLE + " e [rouagesenchantes]. [jouer]", "Jogar agora no browser"),
    faq=[
        ("Os jogos do Conte Games Studio são grátis?", "Sim. Todos os jogos e aplicações do estúdio podem ser descarregados gratuitamente."),
        ("Em que telemóveis posso jogar?", "Os jogos saem para iPhone e iPad na App Store, e a maioria também para Android no Google Play. Os botões de cada jogo levam diretamente à loja certa."),
        ("É preciso instalar alguma coisa para jogar?", "Não necessariamente: seis jogos jogam-se diretamente no browser em contegames.com/jouer/. Os outros descarregam-se gratuitamente na App Store ou no Google Play."),
        ("Quem cria estes jogos?", "O Conte Games Studio, um estúdio independente fundado por Anthony em Saint-Chamond, França. Podes escrever para contegamesstudio@gmail.com."),
    ],
)

T4["vi"] = dict(
    title="Conte Games Studio | Game miễn phí cho iPhone và Android: xếp hình, giải đố, ô chữ",
    desc="Game di động miễn phí cho iPhone và Android: game xếp hình, giải đố trí tuệ, ô chữ, câu đố, game hành động, đua xe và game chơi ngay trên trình duyệt, từ một studio độc lập của Pháp với phong cách vẽ tay.",
    h2="Game miễn phí cho iPhone và Android",
    intro="Conte Games Studio là một studio game độc lập ở Saint-Chamond, Pháp. Studio làm các game di động miễn phí trong những thế giới vẽ tay đầy rồng, lâu đài và phép thuật: game trí tuệ, xếp hình, ô chữ, câu đố, game hành động, đua xe và thể thao, game cờ bàn và một ứng dụng sức khỏe. Mỗi game có trang riêng với video và liên kết tải về.",
    cats=[
        ("Game giải đố trí tuệ", "[sauvequifleche], nơi bạn đưa từng mũi tên ra khỏi bàn chơi, [gnomedescavernes] với những ghi đường ray, [royaumedesrunes] với các khối rune rơi xuống, [chateaudeslumieres] với những tấm gương dẫn đường cho ánh sáng, [rouagesenchantes] với các bánh răng, [effetdomino] với những phản ứng dây chuyền và [atelieralchimiste] để phân loại thuốc phép. Đã có trên Android, sắp có trên iPhone: [tailleurdenuages]."),
        ("Xếp hình và game ghép 3", "[tableauxensorceles]: 50 bức tranh để ghép theo kiểu xếp hình cổ điển hoặc trượt ô, không quảng cáo, và [jardinsdecristal], game ghép 3 để hồi sinh những khu vườn phép thuật."),
        ("Ô chữ, câu đố và trí nhớ", "[royaumedesmotscroises] để giải ô chữ và xây một ngôi làng trung cổ, [royaumedesenigmes] để ghép biểu tượng và đánh bại trùm, [grimoiredestroislunes], game trí nhớ phép thuật, và [colonnesdolympe] để ghi nhớ sơ đồ ngôi đền rồi dựng lại từng cột."),
        ("Game hành động và arcade", "[cocoboum] để bắn vỡ bong bóng khi đấu tay đôi, [caligulavsgladiators] để chiến đấu trong đấu trường, [serpentdesrunes], game rắn săn mồi với một con rồng, [petitdragon], game đi cảnh vẽ tay, [bastionboule] với khẩu đại bác phá đổ pháo đài, và [aeropistils] để lái máy bay chiến đấu với những trùm cơ khí khổng lồ."),
        ("Đua xe, thể thao và khéo léo", "[minigrandprix] để đua xe mini, [ninoskate] để đua ván trượt, [mangafoot] để đá bóng phong cách manga, [rouelibrebmx] để biểu diễn xe đạp BMX, [cirquedudernierfil] để nhào lộn trên đu bay và [billedevasion] để lăn viên bi thép qua mê cung."),
        ("Game cờ bàn", "[dominoclubriviera] để chơi domino trên sân hiên ở Riviera năm 1962 và [legrandhotel] để chơi cờ vua và cờ đam 3D."),
        ("Sức khỏe", "[mieuxchaquejour], ứng dụng yoga và dinh dưỡng giúp bạn tiến bộ hơn mỗi ngày."),
    ],
    play=("Chơi trên trình duyệt", "Sáu game có thể chơi miễn phí ngay trên trình duyệt, trên máy tính hoặc điện thoại, không cần cài đặt: " + PLAYABLE + " và [rouagesenchantes]. [jouer]", "Chơi ngay trên trình duyệt"),
    faq=[
        ("Game của Conte Games Studio có miễn phí không?", "Có. Tất cả game và ứng dụng của studio đều tải về miễn phí."),
        ("Có thể chơi trên điện thoại nào?", "Các game phát hành cho iPhone và iPad trên App Store, và phần lớn cũng có cho Android trên Google Play. Nút của mỗi game đưa bạn thẳng đến đúng cửa hàng."),
        ("Có cần cài gì để chơi không?", "Không nhất thiết: sáu game có thể chơi ngay trên trình duyệt tại contegames.com/jouer/. Các game khác tải miễn phí từ App Store hoặc Google Play."),
        ("Ai làm những game này?", "Conte Games Studio, một studio độc lập do Anthony thành lập ở Saint-Chamond, Pháp. Bạn có thể viết thư đến contegamesstudio@gmail.com."),
    ],
)

T4["th"] = dict(
    title="Conte Games Studio | เกมฟรีสำหรับ iPhone และ Android: เกมปริศนา ฝึกสมอง อักษรไขว้",
    desc="เกมมือถือฟรีสำหรับ iPhone และ Android: เกมปริศนา เกมฝึกสมอง อักษรไขว้ เกมแอ็กชัน เกมแข่งรถ และเกมที่เล่นได้บนเบราว์เซอร์ จากสตูดิโออิสระฝรั่งเศสสไตล์ภาพวาดมือ",
    h2="เกมฟรีสำหรับ iPhone และ Android",
    intro="Conte Games Studio เป็นสตูดิโอเกมอิสระในเมืองแซ็ง-ชามง ประเทศฝรั่งเศส สร้างเกมมือถือฟรีในโลกที่วาดด้วยมือ เต็มไปด้วยมังกร ปราสาท และเวทมนตร์ ทั้งเกมฝึกสมอง จิ๊กซอว์ อักษรไขว้ ปริศนา เกมแอ็กชัน เกมแข่งรถและกีฬา เกมกระดาน และแอปเพื่อสุขภาพ ทุกเกมมีหน้าของตัวเองพร้อมวิดีโอและลิงก์ดาวน์โหลด",
    cats=[
        ("เกมปริศนาและฝึกสมอง", "[sauvequifleche] ที่ต้องพาลูกศรทุกอันออกจากกระดาน, [gnomedescavernes] กับการสับรางรถไฟ, [royaumedesrunes] กับบล็อกรูนที่ร่วงลงมา, [chateaudeslumieres] กับกระจกที่นำทางแสง, [rouagesenchantes] กับฟันเฟือง, [effetdomino] กับปฏิกิริยาลูกโซ่ และ [atelieralchimiste] สำหรับแยกยาวิเศษ มีบน Android แล้ว และเร็ว ๆ นี้บน iPhone: [tailleurdenuages]"),
        ("จิ๊กซอว์และเกมจับคู่สาม", "[tableauxensorceles]: ภาพวาด 50 ภาพให้ต่อแบบจิ๊กซอว์คลาสสิกหรือแบบเลื่อนช่อง ไม่มีโฆษณา และ [jardinsdecristal] เกมจับคู่สามเพื่อฟื้นฟูสวนต้องมนตร์"),
        ("อักษรไขว้ ปริศนา และความจำ", "[royaumedesmotscroises] สำหรับเล่นอักษรไขว้และสร้างหมู่บ้านยุคกลาง, [royaumedesenigmes] สำหรับจับคู่สัญลักษณ์และปราบบอส, [grimoiredestroislunes] เกมฝึกความจำแสนวิเศษ และ [colonnesdolympe] ที่ต้องจำแผนผังวิหารแล้วสร้างเสาขึ้นใหม่"),
        ("เกมแอ็กชันและอาร์เคด", "[cocoboum] สำหรับยิงฟองสบู่ให้แตกในการดวล, [caligulavsgladiators] สำหรับต่อสู้ในสนามประลอง, [serpentdesrunes] เกมงูกับมังกร, [petitdragon] เกมแพลตฟอร์มวาดมือ, [bastionboule] กับปืนใหญ่ที่ถล่มป้อมปราการ และ [aeropistils] สำหรับขับเครื่องบินสู้กับบอสจักรกลยักษ์"),
        ("เกมแข่งรถ กีฬา และทักษะ", "[minigrandprix] เกมแข่งรถคันจิ๋ว, [ninoskate] เกมแข่งสเก็ตบอร์ด, [mangafoot] เกมฟุตบอลสไตล์มังงะ, [rouelibrebmx] เกมเล่นท่าจักรยาน BMX, [cirquedudernierfil] เกมกายกรรมโหนบาร์ และ [billedevasion] เกมกลิ้งลูกเหล็กผ่านเขาวงกต"),
        ("เกมกระดาน", "[dominoclubriviera] เล่นโดมิโนบนระเบียงริเวียราปี 1962 และ [legrandhotel] เล่นหมากรุกและหมากฮอสแบบ 3 มิติ"),
        ("สุขภาพ", "[mieuxchaquejour] แอปโยคะและโภชนาการ เพื่อให้ดีขึ้นทีละนิดทุกวัน"),
    ],
    play=("เล่นบนเบราว์เซอร์", "หกเกมเล่นฟรีได้ทันทีบนเบราว์เซอร์ ทั้งบนคอมพิวเตอร์และมือถือ โดยไม่ต้องติดตั้งอะไร: " + PLAYABLE + " และ [rouagesenchantes] [jouer]", "เล่นเลยบนเบราว์เซอร์"),
    faq=[
        ("เกมของ Conte Games Studio ฟรีไหม?", "ฟรี เกมและแอปทั้งหมดของสตูดิโอดาวน์โหลดได้ฟรี"),
        ("เล่นบนโทรศัพท์รุ่นไหนได้บ้าง?", "เกมออกสำหรับ iPhone และ iPad บน App Store และส่วนใหญ่มีสำหรับ Android บน Google Play ด้วย ปุ่มของแต่ละเกมจะพาคุณไปยังร้านค้าที่ถูกต้องโดยตรง"),
        ("ต้องติดตั้งอะไรก่อนเล่นไหม?", "ไม่จำเป็น หกเกมเล่นได้ทันทีบนเบราว์เซอร์ที่ contegames.com/jouer/ ส่วนเกมอื่นดาวน์โหลดฟรีจาก App Store หรือ Google Play"),
        ("ใครเป็นผู้สร้างเกมเหล่านี้?", "Conte Games Studio สตูดิโออิสระที่ Anthony ก่อตั้งในเมืองแซ็ง-ชามง ประเทศฝรั่งเศส ติดต่อได้ที่ contegamesstudio@gmail.com"),
    ],
)

T4["id"] = dict(
    title="Conte Games Studio | Game gratis untuk iPhone dan Android: puzzle, asah otak, TTS",
    desc="Game mobile gratis untuk iPhone dan Android: game puzzle, asah otak, teka-teki silang, teka-teki, game aksi, balapan, dan game yang bisa dimainkan di browser, dari studio independen Prancis bergaya lukisan tangan.",
    h2="Game gratis untuk iPhone dan Android",
    intro="Conte Games Studio adalah studio game independen di Saint-Chamond, Prancis. Studio ini membuat game mobile gratis di dunia yang dilukis dengan tangan, penuh naga, kastel, dan sihir: game asah otak, puzzle, teka-teki silang, teka-teki, game aksi, balapan dan olahraga, permainan papan, serta aplikasi kesehatan. Setiap game punya halaman sendiri dengan video dan tautan unduhan.",
    cats=[
        ("Game puzzle dan asah otak", "[sauvequifleche], tempat kamu mengeluarkan setiap panah dari papan, [gnomedescavernes] dengan wesel relnya, [royaumedesrunes] dengan balok rune yang berjatuhan, [chateaudeslumieres] dengan cermin yang menuntun cahaya, [rouagesenchantes] dengan roda giginya, [effetdomino] dengan reaksi berantainya, dan [atelieralchimiste] untuk menyortir ramuan. Sudah ada di Android, segera hadir di iPhone: [tailleurdenuages]."),
        ("Jigsaw dan match-3", "[tableauxensorceles]: 50 lukisan untuk disusun sebagai jigsaw klasik atau puzzle geser, tanpa iklan, dan [jardinsdecristal], game match-3 untuk memulihkan taman-taman ajaib."),
        ("Teka-teki silang, teka-teki, dan daya ingat", "[royaumedesmotscroises] untuk mengisi teka-teki silang dan membangun desa abad pertengahan, [royaumedesenigmes] untuk mencocokkan simbol dan mengalahkan bos, [grimoiredestroislunes], game daya ingat yang ajaib, dan [colonnesdolympe] untuk mengingat denah kuil lalu membangun ulang tiap tiang."),
        ("Game aksi dan arcade", "[cocoboum] untuk memecahkan gelembung dalam duel, [caligulavsgladiators] untuk bertarung di arena, [serpentdesrunes], game ular dengan seekor naga, [petitdragon], game platform lukisan tangan, [bastionboule] dengan meriam yang merobohkan benteng, dan [aeropistils] untuk menerbangkan pesawat melawan bos mesin raksasa."),
        ("Balapan, olahraga, dan ketangkasan", "[minigrandprix] untuk balapan mobil mini, [ninoskate] untuk balapan skateboard, [mangafoot] untuk sepak bola gaya manga, [rouelibrebmx] untuk aksi BMX, [cirquedudernierfil] untuk akrobat trapeze, dan [billedevasion] untuk menggulirkan bola baja melewati labirin."),
        ("Permainan papan", "[dominoclubriviera] untuk bermain domino di teras Riviera tahun 1962 dan [legrandhotel] untuk catur dan dam dalam 3D."),
        ("Kesehatan", "[mieuxchaquejour], aplikasi yoga dan nutrisi agar sedikit lebih baik setiap hari."),
    ],
    play=("Main di browser", "Enam game bisa dimainkan gratis langsung di browser, di komputer atau ponsel, tanpa memasang apa pun: " + PLAYABLE + ", dan [rouagesenchantes]. [jouer]", "Main sekarang di browser"),
    faq=[
        ("Apakah game Conte Games Studio gratis?", "Ya. Semua game dan aplikasi studio ini bisa diunduh gratis."),
        ("Bisa dimainkan di ponsel apa saja?", "Game dirilis untuk iPhone dan iPad di App Store, dan sebagian besar juga untuk Android di Google Play. Tombol di setiap game langsung membawamu ke toko yang tepat."),
        ("Apakah harus memasang sesuatu untuk bermain?", "Tidak harus: enam game bisa dimainkan langsung di browser di contegames.com/jouer/. Game lainnya diunduh gratis dari App Store atau Google Play."),
        ("Siapa pembuat game ini?", "Conte Games Studio, studio independen yang didirikan Anthony di Saint-Chamond, Prancis. Kamu bisa menulis ke contegamesstudio@gmail.com."),
    ],
)

T4["ky"] = dict(
    title="Conte Games Studio | iPhone жана Android үчүн акысыз оюндар: пазл, баш катырма, кроссворд",
    desc="iPhone жана Android үчүн акысыз мобилдик оюндар: пазлдар, баш катырма оюндар, кроссворддор, табышмактар, экшн жана жарыш оюндары, ошондой эле браузерде ойнолуучу оюндар. Колдон тартылган стилдеги көз карандысыз француз студиясынан.",
    h2="iPhone жана Android үчүн акысыз оюндар",
    intro="Conte Games Studio — Франциянын Сен-Шамон шаарындагы көз карандысыз оюн студиясы. Ал ажыдаар, сепил жана сыйкырга толгон, колдон тартылган дүйнөлөрдө акысыз мобилдик оюндарды жасайт: баш катырмалар, пазлдар, кроссворддор, табышмактар, экшн, жарыш жана спорт оюндары, стол оюндары жана ден соолук үчүн тиркеме. Ар бир оюндун видеосу жана жүктөө шилтемелери бар өз барагы бар.",
    cats=[
        ("Баш катырма жана логикалык оюндар", "[sauvequifleche] — тактадан ар бир жебени чыгаруу керек, [gnomedescavernes] жана анын темир жол бургучтары, [royaumedesrunes] жана анын кулап түшкөн руна блоктору, [chateaudeslumieres] жана жарыкты багыттаган күзгүлөрү, [rouagesenchantes] жана анын тиштүү дөңгөлөктөрү, [effetdomino] жана анын чынжырлуу реакциялары, ошондой эле дарыларды иреттөө үчүн [atelieralchimiste]. Android'де бар, жакында iPhone'до: [tailleurdenuages]."),
        ("Пазлдар жана «үчтү бириктир»", "[tableauxensorceles]: кадимки пазл же жылма пазл катары чогултула турган 50 сүрөт, жарнамасыз, жана [jardinsdecristal] — сыйкырдуу бактарды калыбына келтирүүчү «үчтү бириктир» оюну."),
        ("Кроссворддор, табышмактар жана эс тутум", "[royaumedesmotscroises] — кроссворд чечип, орто кылымдагы айыл куруу үчүн, [royaumedesenigmes] — белгилерди бириктирип, босстарды жеңүү үчүн, [grimoiredestroislunes] — сыйкырдуу эс тутум оюну, жана [colonnesdolympe] — ибадаткананын планын эстеп, мамыларды кайра куруу үчүн."),
        ("Экшн жана аркада оюндары", "[cocoboum] — дуэлде көбүкчөлөрдү жардыруу үчүн, [caligulavsgladiators] — аренада салгылашуу үчүн, [serpentdesrunes] — ажыдаары бар жылан оюну, [petitdragon] — колдон тартылган платформер, [bastionboule] — чептерди кулаткан замбирек, жана [aeropistils] — учак айдап, алп механикалык босстор менен салгылашуу үчүн."),
        ("Жарыш, спорт жана чеберчилик", "[minigrandprix] — кичинекей машиналар жарышы, [ninoskate] — скейтборд жарышы, [mangafoot] — манга стилиндеги футбол, [rouelibrebmx] — BMX трюктары, [cirquedudernierfil] — трапециядагы акробатика, жана [billedevasion] — болот топту лабиринт аркылуу жылдыруу."),
        ("Стол оюндары", "[dominoclubriviera] — 1962-жылдагы Ривьерадагы террасада домино, жана [legrandhotel] — 3D форматтагы шахмат жана шашки."),
        ("Ден соолук", "[mieuxchaquejour] — күн сайын бир аз жакшыруу үчүн йога жана тамактануу тиркемеси."),
    ],
    play=("Браузерде ойноо", "Алты оюнду компьютерде же телефондо эч нерсе орнотпостон, түз эле браузерде акысыз ойносо болот: " + PLAYABLE + " жана [rouagesenchantes]. [jouer]", "Азыр браузерде ойноо"),
    faq=[
        ("Conte Games Studio оюндары акысызбы?", "Ооба. Студиянын бардык оюндары жана тиркемелери акысыз жүктөлөт."),
        ("Кайсы телефондордо ойносо болот?", "Оюндар App Store'до iPhone жана iPad үчүн чыгат, ал эми көпчүлүгү Google Play'де Android үчүн да бар. Ар бир оюндун баскычтары түз эле керектүү дүкөнгө алып барат."),
        ("Ойноо үчүн бир нерсе орнотуу керекпи?", "Сөзсүз эмес: алты оюнду contegames.com/jouer/ дарегинде түз эле браузерде ойносо болот. Калгандарын App Store же Google Play'ден акысыз жүктөп алыңыз."),
        ("Бул оюндарды ким жасайт?", "Conte Games Studio — Anthony Франциянын Сен-Шамон шаарында негиздеген көз карандысыз студия. contegamesstudio@gmail.com дарегине жазсаңыз болот."),
    ],
)

T4["mg"] = dict(
    title="Conte Games Studio | Lalao maimaim-poana ho an'ny iPhone sy Android: piozila, lalao saina",
    desc="Lalao finday maimaim-poana ho an'ny iPhone sy Android: piozila, lalao fisainana, teny mifanapaka, ankamantatra, lalao hetsika, hazakazaka ary lalao azo ilalaovana ao amin'ny navigateur, avy amin'ny studio frantsay tsy miankina manana endrika voaloko tanana.",
    h2="Lalao maimaim-poana ho an'ny iPhone sy Android",
    intro="Conte Games Studio dia studio lalao tsy miankina any Saint-Chamond, any Frantsa. Manao lalao finday maimaim-poana ao anatin'ny tontolo voaloko tanana feno dragona, lapa ary majia izy: lalao fisainana, piozila, teny mifanapaka, ankamantatra, lalao hetsika, hazakazaka sy fanatanjahantena, lalao an-databatra ary fampiharana ho an'ny fahasalamana. Samy manana ny pejiny misy horonan-tsary sy rohy hisintonana ny lalao tsirairay.",
    cats=[
        ("Lalao fisainana sy lojika", "[sauvequifleche], izay tsy maintsy hamoahanao ny zana-tsipìka rehetra amin'ny solaitra, [gnomedescavernes] sy ny fanovana lalamby, [royaumedesrunes] sy ny vato rune milatsaka, [chateaudeslumieres] sy ny fitaratra mitarika ny hazavana, [rouagesenchantes] sy ny kodiaran-tsofiny, [effetdomino] sy ny fihetsika mifandimby, ary [atelieralchimiste] hanavahana ny fanafody majika. Efa ao amin'ny Android, ho avy tsy ho ela amin'ny iPhone: [tailleurdenuages]."),
        ("Piozila sy lalao match-3", "[tableauxensorceles]: sary hosodoko 50 hambarana ho piozila mahazatra na piozila mihetsika, tsy misy dokam-barotra, ary [jardinsdecristal], lalao match-3 hamerenana ny hakanton'ireo zaridaina majika."),
        ("Teny mifanapaka, ankamantatra ary fitadidiana", "[royaumedesmotscroises] hamahana teny mifanapaka sy hanorenana tanàna tamin'ny Moyen Âge, [royaumedesenigmes] hampifanaraka marika sy handresy ireo lehibe, [grimoiredestroislunes], lalao fitadidiana majika, ary [colonnesdolympe] hitadidy ny drafitry ny tempoly ka hanorina indray ireo andry."),
        ("Lalao hetsika sy arcade", "[cocoboum] hanapotehana bulles amin'ny ady tokana, [caligulavsgladiators] hiadiana ao amin'ny kianja, [serpentdesrunes], lalao bibilava miaraka amin'ny dragona, [petitdragon], lalao platform voaloko tanana, [bastionboule] sy ny tafondro mandrava trano mimanda, ary [aeropistils] hitondrana fiaramanidina hiady amin'ireo milina goavana."),
        ("Hazakazaka, fanatanjahantena ary fahaizana", "[minigrandprix] hazakazaka fiara kely, [ninoskate] hazakazaka skateboard, [mangafoot] baolina kitra amin'ny endrika manga, [rouelibrebmx] fihetsika BMX, [cirquedudernierfil] akrobatika amin'ny trapèze, ary [billedevasion] hitarihana baolina vy ao anaty labyrinthe."),
        ("Lalao an-databatra", "[dominoclubriviera] hilalaovana domino eo amin'ny terasy any Riviera tamin'ny 1962 ary [legrandhotel] hilalaovana echecs sy dame amin'ny 3D."),
        ("Fahasalamana", "[mieuxchaquejour], fampiharana yoga sy sakafo mba hihatsara kely isan'andro."),
    ],
    play=("Milalao ao amin'ny navigateur", "Lalao enina no azo ilalaovana maimaim-poana mivantana ao amin'ny navigateur, amin'ny solosaina na finday, tsy mila mametraka na inona na inona: " + PLAYABLE + " ary [rouagesenchantes]. [jouer]", "Milalao izao ao amin'ny navigateur"),
    faq=[
        ("Maimaim-poana ve ny lalao avy amin'ny Conte Games Studio?", "Eny. Azo sintomina maimaim-poana avokoa ny lalao sy fampiharana rehetra ataon'ny studio."),
        ("Amin'ny finday inona no azo ilalaovana?", "Mivoaka ho an'ny iPhone sy iPad ao amin'ny App Store ny lalao, ary ny ankamaroany dia misy koa ho an'ny Android ao amin'ny Google Play. Ny bokotra amin'ny lalao tsirairay dia mitondra mivantana any amin'ny fivarotana mety."),
        ("Tsy maintsy mametraka zavatra ve vao afaka milalao?", "Tsy voatery: lalao enina no azo ilalaovana mivantana ao amin'ny navigateur ao amin'ny contegames.com/jouer/. Ny hafa dia sintomina maimaim-poana ao amin'ny App Store na Google Play."),
        ("Iza no mamorona ireo lalao ireo?", "Conte Games Studio, studio tsy miankina naorin'i Anthony tao Saint-Chamond, any Frantsa. Azonao atao ny manoratra any amin'ny contegamesstudio@gmail.com."),
    ],
)

T4["sn"] = dict(
    title="Conte Games Studio | Mitambo yemahara yeiPhone neAndroid: mapuzzle, mitambo yekufunga",
    desc="Mitambo yenhare yemahara yeiPhone neAndroid: mapuzzle, mitambo yekufunga, crossword, zvirahwe, mitambo yekurwa, mijaho uye mitambo inotambirwa mubrowser, kubva kustudio yakazvimiririra yekuFrance ine maitiro akapendwa nemaoko.",
    h2="Mitambo yemahara yeiPhone neAndroid",
    intro="Conte Games Studio istudio yemitambo yakazvimiririra iri muSaint-Chamond, kuFrance. Inogadzira mitambo yenhare yemahara munyika dzakapendwa nemaoko dzizere nemadhiragoni, nhare dzamambo nemashiripiti: mitambo yekufunga, mapuzzle, crossword, zvirahwe, mitambo yekurwa nemijaho, mitambo yebhodhi uye app yehutano. Mutambo wega wega une peji yawo ine vhidhiyo nemalink ekudhawunirodha.",
    cats=[
        ("Mitambo yekufunga nemapuzzle", "[sauvequifleche], paunofanira kubvisa museve wega wega pabhodhi, [gnomedescavernes] nemakwiringwe ayo ezvitima, [royaumedesrunes] nezvidhinha zvayo zvemarune zvinodonha, [chateaudeslumieres] nemagirazi anotungamira chiedza, [rouagesenchantes] namavhiri ayo, [effetdomino] nezvidhinha zvayo zvinowisirana, uye [atelieralchimiste] yekuronga mishonga yemashiripiti. Yatova paAndroid, ichauya paiPhone: [tailleurdenuages]."),
        ("Mapuzzle nemitambo yematch-3", "[tableauxensorceles]: mifananidzo 50 yekubatanidza sepuzzle yakajairika kana puzzle inotsvedza, pasina zviziviso, uye [jardinsdecristal], mutambo wematch-3 wekudzorera runako rwemagadheni emashiripiti."),
        ("Crossword, zvirahwe nendangariro", "[royaumedesmotscroises] yekugadzirisa crossword nekuvaka musha wekare, [royaumedesenigmes] yekubatanidza zviratidzo nekukunda vavengi vakuru, [grimoiredestroislunes], mutambo wendangariro wemashiripiti, uye [colonnesdolympe] yekuyeuka mepu yetemberi wobva wavakazve mbiru."),
        ("Mitambo yekurwa ne-arcade", "[cocoboum] yekuputsa mabhuru mumakwikwi, [caligulavsgladiators] yekurwa munhandare, [serpentdesrunes], mutambo wenyoka une dhiragoni, [petitdragon], mutambo weplatform wakapendwa nemaoko, [bastionboule] nekanoni yayo inoputsa nhare, uye [aeropistils] yekubhururuka nendege uchirwisana nemichina mihombe."),
        ("Mijaho, mitambo neunyanzvi", "[minigrandprix] yemijaho yemotokari diki, [ninoskate] yemijaho yeskateboard, [mangafoot] yenhabvu yemaitiro emanga, [rouelibrebmx] yezvinoshamisa zveBMX, [cirquedudernierfil] yeacrobatics patrapeze, uye [billedevasion] yekutungamira bhora resimbi mumazemaze."),
        ("Mitambo yebhodhi", "[dominoclubriviera] yekutamba domino pavharanda reRiviera muna 1962 uye [legrandhotel] yechess nedrafts mu3D."),
        ("Hutano", "[mieuxchaquejour], app yeyoga nekudya kwakanaka kuti uvandudzike zuva nezuva."),
    ],
    play=("Tamba mubrowser", "Mitambo mitanhatu inogona kutambwa mahara mubrowser, pakombiyuta kana parunhare, pasina kuisa chinhu: " + PLAYABLE + " uye [rouagesenchantes]. [jouer]", "Tamba iye zvino mubrowser"),
    faq=[
        ("Mitambo yeConte Games Studio mahara here?", "Hongu. Mitambo yose nemaapp estudio anodhawunirodhwa mahara."),
        ("Ndingatamba pamafoni api?", "Mitambo inobuda yeiPhone neiPad paApp Store, uye mizhinji iri zvakare yeAndroid paGoogle Play. Mabhatani emutambo wega wega anokuendesa zvakananga kuchitoro chakakodzera."),
        ("Ndinofanira kuisa chimwe chinhu here kuti nditambe?", "Kwete nguva dzose: mitambo mitanhatu inotambirwa zvakananga mubrowser pacontegames.com/jouer/. Imwe yose unoidhawunirodha mahara paApp Store kana Google Play."),
        ("Ndiani anogadzira mitambo iyi?", "Conte Games Studio, studio yakazvimiririra yakavambwa naAnthony muSaint-Chamond, kuFrance. Unogona kunyorera contegamesstudio@gmail.com."),
    ],
)

T4["haw"] = dict(
    title="Conte Games Studio | Nā pāʻani manuahi no ka iPhone a me ka Android: nā nane, nā huaʻōlelo kea",
    desc="Nā pāʻani kelepona manuahi no ka iPhone a me ka Android: nā pāʻani nane, nā pāʻani noʻonoʻo, nā huaʻōlelo kea, nā pāʻani hana, nā heihei a me nā pāʻani hiki ke pāʻani ʻia ma ka polokalamu kele pūnaewele, mai kekahi hale hana kūʻokoʻa Palani me ke kaila pena lima.",
    h2="Nā pāʻani manuahi no ka iPhone a me ka Android",
    intro="He hale hana pāʻani kūʻokoʻa ʻo Conte Games Studio ma Saint-Chamond, ma Palani. Hana ʻo ia i nā pāʻani kelepona manuahi i loko o nā ao i pena ʻia me ka lima, piha i nā kelekona, nā hale kākela a me ka hoʻokalakupua: nā pāʻani noʻonoʻo, nā nane ʻāpana, nā huaʻōlelo kea, nā nane, nā pāʻani hana, nā heihei a me nā haʻuki, nā pāʻani papa a me kekahi polokalamu no ke olakino. He ʻaoʻao ponoʻī ko kēlā me kēia pāʻani, me kahi wikiō a me nā loulou hoʻoiho.",
    cats=[
        ("Nā pāʻani noʻonoʻo", "ʻO [sauvequifleche], kahi e hoʻopuka ai ʻoe i kēlā me kēia pua mai ka papa, ʻo [gnomedescavernes] me kona mau ala kaʻaahi, ʻo [royaumedesrunes] me kona mau poloka rune e hāʻule ana, ʻo [chateaudeslumieres] me kona mau aniani e alakaʻi ana i ka mālamalama, ʻo [rouagesenchantes] me kona mau huila niho, ʻo [effetdomino] me kona mau domino e hina pū ana, a ʻo [atelieralchimiste] e hoʻokaʻawale ai i nā lāʻau kupua. Aia ma ka Android, e hiki koke mai ana ma ka iPhone: ʻo [tailleurdenuages]."),
        ("Nā nane ʻāpana a me ka match-3", "ʻO [tableauxensorceles]: 50 mau kiʻi pena e hoʻohui ai ma ke ʻano nane ʻāpana a i ʻole nane paheʻe, me ka ʻole o nā hoʻolaha, a ʻo [jardinsdecristal], he pāʻani match-3 e hoʻihoʻi ai i ka nani o nā māla kupua."),
        ("Nā huaʻōlelo kea, nā nane a me ka hoʻomanaʻo", "ʻO [royaumedesmotscroises] e hoʻoponopono ai i nā huaʻōlelo kea a kūkulu i kekahi kauhale kahiko, ʻo [royaumedesenigmes] e hoʻohui ai i nā hōʻailona a lanakila ma luna o nā ʻenemi nui, ʻo [grimoiredestroislunes], he pāʻani hoʻomanaʻo kupua, a ʻo [colonnesdolympe] e hoʻomanaʻo ai i ka palapala o ka luakini a kūkulu hou i nā kia."),
        ("Nā pāʻani hana a me ka arcade", "ʻO [cocoboum] e pohā ai i nā huʻa i ka hoʻokūkū, ʻo [caligulavsgladiators] e kaua ai ma ke kahua, ʻo [serpentdesrunes], he pāʻani nahesa me ke kelekona, ʻo [petitdragon], he pāʻani lele i pena ʻia me ka lima, ʻo [bastionboule] me kona pū kuniahi e hoʻohiolo ana i nā pā kaua, a ʻo [aeropistils] e hoʻokele ai i ka mokulele e kūʻē i nā mīkini nunui."),
        ("Nā heihei, nā haʻuki a me ke akamai", "ʻO [minigrandprix] no ka heihei kaʻa liʻiliʻi, ʻo [ninoskate] no ka heihei papa holo, ʻo [mangafoot] no ka pōpeku ma ke kaila manga, ʻo [rouelibrebmx] no nā hana BMX, ʻo [cirquedudernierfil] no ka lele ma ke kowali kiʻekiʻe, a ʻo [billedevasion] e alakaʻi ai i kahi pōpō kila ma loko o ka nane ala."),
        ("Nā pāʻani papa", "ʻO [dominoclubriviera] no ka pāʻani domino ma kahi lānai ma Riviera i ka makahiki 1962, a ʻo [legrandhotel] no ka chess a me ka checkers ma 3D."),
        ("Ke olakino", "ʻO [mieuxchaquejour], he polokalamu yoga a me ka ʻai pono e ʻoi aku ai ka maikaʻi i kēlā me kēia lā."),
    ],
    play=("Pāʻani ma ka polokalamu kele pūnaewele", "Hiki ke pāʻani manuahi ʻia ʻeono mau pāʻani ma ka polokalamu kele pūnaewele, ma ke kamepiula a i ʻole ke kelepona, me ka hoʻouka ʻole i kekahi mea: " + PLAYABLE + " a me [rouagesenchantes]. [jouer]", "Pāʻani i kēia manawa"),
    faq=[
        ("He manuahi anei nā pāʻani a Conte Games Studio?", "ʻAe. Hiki ke hoʻoiho manuahi ʻia nā pāʻani a me nā polokalamu a pau o ka hale hana."),
        ("Ma nā kelepona hea e hiki ai ke pāʻani?", "Puka nā pāʻani no ka iPhone a me ka iPad ma ka App Store, a aia ka hapanui no ka Android ma ka Google Play. Lawe pololei nā pihi o kēlā me kēia pāʻani iā ʻoe i ka hale kūʻai kūpono."),
        ("Pono anei e hoʻouka i kekahi mea e pāʻani ai?", "ʻAʻole pono: hiki ke pāʻani pololei ʻia ʻeono mau pāʻani ma ka polokalamu kele pūnaewele ma contegames.com/jouer/. Hoʻoiho manuahi ʻia nā pāʻani ʻē aʻe mai ka App Store a i ʻole Google Play."),
        ("Na wai e hana i kēia mau pāʻani?", "Na Conte Games Studio, he hale hana kūʻokoʻa i hoʻokumu ʻia e Anthony ma Saint-Chamond, ma Palani. Hiki iā ʻoe ke kākau iā contegamesstudio@gmail.com."),
    ],
)
