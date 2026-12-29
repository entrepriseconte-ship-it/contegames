(() => {
  'use strict';

  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const mobile = matchMedia('(max-width: 520px)');
  const button = document.querySelector('.motion-control');
  const sky = document.getElementById('dragon-sky');
  const ctx = sky.getContext('2d');
  let paused = reducedMotion.matches;
  let elapsed = 0;
  let lastTick = 0;
  let request = 0;
  let width = 0;
  let height = 0;
  let carvers = [];
  let resizeVersion = 0;

  function loadImage(src) {
    return new Promise((resolve, reject) => {
      const image = new Image();
      image.onload = () => resolve(image);
      image.onerror = reject;
      image.src = src;
    });
  }

  const images = new Map();
  function asset(name) {
    if (!images.has(name)) images.set(name, loadImage(`/assets/${name}`));
    return images.get(name);
  }

  let dragon;
  let header = 0;
  // Wingbeat frames, in-betweened offline from the painted poses and registered at the shoulder.
  // Frames 0 to 12 raise the wings from the glide to the top; 13 to 18 lower them below the glide.
  const cell = [429, 372];
  const origin = [259.2, 275.2];
  const resolution = .8;
  const columns = 5;
  const raise = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
  const lower = [0, 13, 14, 15, 16, 17, 18];
  const flapTime = 1.8;
  const flaps = 2;
  // Farthest first: the small dragon flies low near the mountains, slower and veiled by the haze.
  const flights = [
    { offset: .58, period: 84, size: .06, y: .2, phase: 4.7, direction: 1, haze: .38 },
    { offset: .76, period: 47, size: .17, y: .17, phase: 2.4, direction: -1, haze: 0 },
    { offset: .25, period: 34, size: .27, y: .215, phase: 0, direction: 1, haze: 0 },
  ];

  // The far dragon is tinted on a scratch canvas so the haze only covers its own pixels.
  const blend = document.createElement('canvas');
  const blendCtx = blend.getContext('2d');

  function drawFrame(target, frame, scale, alpha) {
    const k = scale / resolution;
    target.globalAlpha = alpha;
    target.drawImage(dragon, (frame % columns) * cell[0], Math.floor(frame / columns) * cell[1], cell[0], cell[1],
      -origin[0] * k, -origin[1] * k, cell[0] * k, cell[1] * k);
  }

  // Wing height from -1 (lowest) to 1 (highest), 0 being the glide. A sine keeps the speed continuous,
  // and the first and last half-beats grow and fade so the wings ease in and out of the glide.
  function wingHeight(cycle) {
    const total = flapTime * flaps;
    if (cycle >= total) return 0;
    const ramp = Math.min(cycle, total - cycle) / (flapTime / 2);
    const envelope = ramp >= 1 ? 1 : ramp * ramp * (3 - 2 * ramp);
    return Math.sin(cycle / flapTime * Math.PI * 2) * envelope;
  }

  function drawWings(target, height, scale) {
    const chain = height >= 0 ? raise : lower;
    const position = Math.abs(height) * (chain.length - 1);
    const index = Math.min(Math.floor(position), chain.length - 2);
    const mix = position - index;
    // Neighbouring frames differ by only a few pixels, so a plain cross-fade between them leaves no ghost.
    drawFrame(target, chain[index], scale, 1);
    if (mix > .01) drawFrame(target, chain[index + 1], scale, mix);
    target.globalAlpha = 1;
  }

  function drawHazy(height, scale, density, haze) {
    const k = scale / resolution * density;
    const w = Math.ceil(cell[0] * k) + 2;
    const h = Math.ceil(cell[1] * k) + 2;
    if (blend.width < w) blend.width = w;
    if (blend.height < h) blend.height = h;
    blendCtx.setTransform(1, 0, 0, 1, 0, 0);
    blendCtx.globalCompositeOperation = 'source-over';
    blendCtx.clearRect(0, 0, blend.width, blend.height);
    blendCtx.setTransform(density, 0, 0, density, origin[0] * k + 1, origin[1] * k + 1);
    drawWings(blendCtx, height, scale);
    // Distant air: tint the dragon towards the pale blue of the far mountains.
    blendCtx.setTransform(1, 0, 0, 1, 0, 0);
    blendCtx.globalCompositeOperation = 'source-atop';
    blendCtx.globalAlpha = haze;
    blendCtx.fillStyle = '#a9bcd6';
    blendCtx.fillRect(0, 0, w, h);
    blendCtx.globalAlpha = 1;
    ctx.drawImage(blend, 0, 0, w, h, -(origin[0] * k + 1) / density, -(origin[1] * k + 1) / density, w / density, h / density);
  }

  function drawDragons(time) {
    if (!ctx || !dragon || !width) return;
    ctx.clearRect(0, 0, width, height);
    const density = Math.min(devicePixelRatio || 1, 2);
    for (const flight of flights) {
      const size = Math.max(flight.size * width, flight.size * 760);
      const progress = (flight.offset + time / flight.period) % 1;
      const x = flight.direction === 1
        ? -size + progress * (width + size * 2)
        : width + size - progress * (width + size * 2);
      // Broad, slow wingbeats alternate with long quiet glides; each downstroke lifts the body a little.
      const wings = wingHeight((time + flight.phase) % 9);
      const y = header + (flight.y - .08) * 650 + Math.sin(time * .19 + flight.phase) * 17 + wings * size * .025;
      ctx.save();
      ctx.translate(x, y);
      ctx.scale(flight.direction, 1);
      ctx.rotate(Math.sin(time * .2 + flight.phase) * .025 - .055);
      if (flight.haze) drawHazy(wings, size / 512, density, flight.haze);
      else drawWings(ctx, wings, size / 512);
      ctx.restore();
    }
  }

  const vertexSource = `
    attribute vec2 a_position;
    varying vec2 v_uv;
    void main() {
      v_uv = vec2((a_position.x + 1.0) * .5, (1.0 - a_position.y) * .5);
      gl_Position = vec4(a_position, 0.0, 1.0);
    }`;
  const fragmentSource = `
    precision mediump float;
    varying vec2 v_uv;
    uniform sampler2D u_image;
    uniform vec4 u_crop;
    uniform vec4 u_heads[3];
    uniform float u_time;
    void main() {
      vec2 uv = v_uv;
      for (int i = 0; i < 3; i++) {
        vec4 head = u_heads[i];
        vec2 d = (v_uv - head.xy) / head.zw;
        float falloff = 1.0 - smoothstep(.25, 1.0, length(d));
        float anchored = falloff * smoothstep(.0, .1, v_uv.y)
          * (1.0 - smoothstep(.88, 1.0, v_uv.y));
        float phase = float(i) * 2.1;
        uv.x -= sin(u_time * .43 + phase) * .0020 * anchored;
        uv.y -= (cos(u_time * .36 + phase) - 1.0) * .0040 * anchored;
      }
      gl_FragColor = texture2D(u_image, u_crop.xy + uv * u_crop.zw);
    }`;

  function shader(gl, type, source) {
    const result = gl.createShader(type);
    gl.shaderSource(result, source);
    gl.compileShader(result);
    if (!gl.getShaderParameter(result, gl.COMPILE_STATUS)) throw new Error('Carving shader unavailable');
    return result;
  }

  function carving(element, image, crop, heads) {
    const canvas = document.createElement('canvas');
    const gl = canvas.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false });
    if (!gl) return null;
    const program = gl.createProgram();
    gl.attachShader(program, shader(gl, gl.VERTEX_SHADER, vertexSource));
    gl.attachShader(program, shader(gl, gl.FRAGMENT_SHADER, fragmentSource));
    gl.linkProgram(program);
    if (!gl.getProgramParameter(program, gl.LINK_STATUS)) return null;
    gl.useProgram(program);
    const buffer = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    const position = gl.getAttribLocation(program, 'a_position');
    gl.enableVertexAttribArray(position);
    gl.vertexAttribPointer(position, 2, gl.FLOAT, false, 0, 0);
    const texture = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, texture);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    // Premultiplied texels keep the hidden colour of transparent pixels out of the edges (Safari showed red fringes).
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, image);
    gl.uniform4fv(gl.getUniformLocation(program, 'u_crop'), crop);
    gl.uniform4fv(gl.getUniformLocation(program, 'u_heads[0]'), heads.flat());
    const clock = gl.getUniformLocation(program, 'u_time');
    const density = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(element.clientWidth * density);
    canvas.height = Math.round(element.clientHeight * density);
    gl.viewport(0, 0, canvas.width, canvas.height);
    element.replaceChildren(canvas);
    element.classList.add('animated-carving');
    const result = {
      element,
      visible: true,
      draw(time) {
        if (!this.visible) return;
        gl.uniform1f(clock, time);
        gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      },
      destroy() {
        observer.unobserve(element);
        element.classList.remove('animated-carving');
        canvas.remove();
        gl.deleteTexture(texture);
        gl.deleteBuffer(buffer);
        gl.deleteProgram(program);
        gl.getExtension('WEBGL_lose_context')?.loseContext();
      },
    };
    observer.observe(element);
    result.draw(0);
    return result;
  }

  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      const item = carvers.find(item => item.element === entry.target);
      if (item) { item.visible = entry.isIntersecting; if (item.visible) item.draw(elapsed); }
    }
  }, { rootMargin: '80px' });

  async function resize() {
    const version = ++resizeVersion;
    width = innerWidth;
    height = innerHeight;
    const density = Math.min(devicePixelRatio || 1, 2);
    sky.width = Math.round(width * density);
    sky.height = Math.round(height * density);
    ctx?.setTransform(density, 0, 0, density, 0, 0);
    header = document.querySelector('.site-header').offsetHeight;
    drawDragons(elapsed);
    const portrait = mobile.matches;
    const [royal, projects] = await Promise.all([
      asset(portrait ? 'top-royal-frame-portrait.webp' : 'top-royal-frame.webp'),
      asset('project-frames-lion-dragon.webp'),
    ]).catch(() => []);
    if (version !== resizeVersion || !royal || !projects) return;
    carvers.forEach(item => item.destroy());
    carvers = [];
    const disabled = [-2, -2, .01, .01];
    const configurations = [
      ['.royal-panel', royal, [0, 0, 1, portrait ? 297 / 1536 : 288.8 / 871],
        portrait ? [[.5, .52, .13, .45], [.10, .3, .10, .3], [.9, .3, .10, .3]]
          : [[.5, .52, .07, .44], [.064, .32, .06, .3], [.936, .32, .06, .3]]],
      ['.lion-panel', projects, [0, 0, 1 / 3, .34], [[.5, .54, .15, .4], disabled, disabled]],
      ['.dragon-panel', projects, [1 / 3, 0, 1 / 3, .34], [[.12, .55, .12, .34], [.88, .55, .12, .34], disabled]],
      ['.nature-panel', projects, [2 / 3, 0, 1 / 3, .34], [[.15, .58, .14, .38], [.89, .56, .12, .35], disabled]],
      ['.tableaux-panel', projects, [0, 0, 1 / 3, .34], [[.5, .54, .15, .4], disabled, disabled]],
    ];
    for (const [selector, image, crop, heads] of configurations) {
      try {
        const result = carving(document.querySelector(`${selector} .frame-top`), image, crop, heads);
        if (result) carvers.push(result);
      } catch (_) { /* The original carved artwork is the static fallback. */ }
    }
    carvers.forEach(item => item.draw(elapsed));
  }

  function tick(timestamp) {
    request = 0;
    if (document.hidden || paused) { lastTick = 0; return; }
    // Every display frame advances by the real time elapsed, so the flight keeps the same pace at 60, 90 or 120 Hz.
    if (lastTick) elapsed += Math.min(timestamp - lastTick, 100) / 1000;
    lastTick = timestamp;
    drawDragons(elapsed);
    carvers.forEach(item => item.draw(elapsed));
    request = requestAnimationFrame(tick);
  }

  const motionLabels = {"fr":["Animer le royaume","Mettre l’animation en pause"],"en":["Animate the kingdom","Pause animation"],"es":["Animar el reino","Pausar animación"],"de":["Königreich animieren","Animation pausieren"],"it":["Anima il regno","Metti in pausa l'animazione"],"pt":["Animar o reino","Pausar animação"],"ja":["アニメーションを再開","アニメーションを一時停止"],"ko":["애니메이션 재생","애니메이션 일시 정지"],"zh-cn":["恢复动画","暂停动画"],"zh-tw":["繼續動畫","暫停動畫"],"hi":["एनिमेशन फिर चलाएँ","एनिमेशन रोकें"],"id":["Lanjutkan animasi","Jeda animasi"],"pt-br":["Continuar animação","Pausar animação"],"es-mx":["Reanudar animación","Pausar animación"],"ar":["استئناف الحركة","إيقاف الحركة مؤقتًا"],"tr":["Animasyonu sürdür","Animasyonu duraklat"],"ru":["Возобновить анимацию","Приостановить анимацию"],"nl":["Animatie hervatten","Animatie pauzeren"],"pl":["Wznów animację","Wstrzymaj animację"],"th":["เล่นภาพเคลื่อนไหวต่อ","หยุดภาพเคลื่อนไหวชั่วคราว"],"vi":["Tiếp tục hoạt ảnh","Tạm dừng hoạt ảnh"],"uk":["Відновити анімацію","Призупинити анімацію"],"sv":["Återuppta animation","Pausa animation"],"ms":["Sambung animasi","Jeda animasi"],"ro":["Reia animația","Pune animația pe pauză"],"el":["Συνέχεια κινούμενων εικόνων","Παύση κινούμενων εικόνων"],"cs":["Obnovit animaci","Pozastavit animaci"],"hu":["Animáció folytatása","Animáció szüneteltetése"],"fi":["Jatka animaatiota","Keskeytä animaatio"],"he":["המשך הנפשה","השהה הנפשה"],"da":["Genoptag animation","Sæt animation på pause"],"nb":["Fortsett animasjonen","Sett animasjonen på pause"],"sk":["Obnoviť animáciu","Pozastaviť animáciu"],"bg":["Продължи анимацията","Спри анимацията"],"hr":["Nastavi animaciju","Pauziraj animaciju"],"sl":["Nadaljuj animacijo","Začasno ustavi animacijo"],"lt":["Tęsti animaciją","Pristabdyti animaciją"],"lv":["Atsākt animāciju","Apturēt animāciju"],"et":["Jätka animatsiooni","Peata animatsioon"],"ca":["Reprèn l'animació","Posa l'animació en pausa"],"is":["Halda hreyfimynd áfram","Gera hlé á hreyfimynd"],"sr":["Настави анимацију","Паузирај анимацију"],"fil":["Ituloy ang animation","I-pause ang animation"],"af":["Hervat animasie","Onderbreek animasie"],"sw":["Endelea na uhuishaji","Sitisha uhuishaji"],"bn":["অ্যানিমেশন আবার চালু করুন","অ্যানিমেশন থামান"],"ta":["அனிமேஷனைத் தொடரவும்","அனிமேஷனை இடைநிறுத்தவும்"],"kk":["Анимацияны жалғастыру","Анимацияны кідірту"],"ka":["ანიმაციის გაგრძელება","ანიმაციის შეჩერება"],"az":["Animasiyanı davam etdir","Animasiyanı dayandır"],"sq":["Vazhdo animacionin","Ndalo animacionin"],"mk":["Продолжи ја анимацијата","Паузирај ја анимацијата"],"hy":["Շարունակել անիմացիան","Դադարեցնել անիմացիան"],"uz":["Animatsiyani davom ettirish","Animatsiyani toʻxtatish"],"gl":["Retomar a animación","Pausar a animación"],"eu":["Jarraitu animazioarekin","Pausatu animazioa"],"mr":["अ‍ॅनिमेशन पुन्हा सुरू करा","अ‍ॅनिमेशन थांबवा"],"te":["యానిమేషన్ కొనసాగించు","యానిమేషన్ ఆపు"],"ne":["एनिमेसन जारी राख्नुहोस्","एनिमेसन रोक्नुहोस्"],"si":["සජීවිකරණය නැවත අරඹන්න","සජීවිකරණය නවත්වන්න"],"pa":["ਐਨੀਮੇਸ਼ਨ ਮੁੜ ਸ਼ੁਰੂ ਕਰੋ","ਐਨੀਮੇਸ਼ਨ ਰੋਕੋ"],"gu":["એનિમેશન ફરી શરૂ કરો","એનિમેશન થોભાવો"],"kn":["ಅನಿಮೇಷನ್ ಮುಂದುವರಿಸಿ","ಅನಿಮೇಷನ್ ನಿಲ್ಲಿಸಿ"],"ml":["ആനിമേഷൻ തുടരുക","ആനിമേഷൻ നിർത്തുക"],"km":["បន្តចលនា","ផ្អាកចលនា"],"lo":["ສືບຕໍ່ພາບເຄື່ອນໄຫວ","ຢຸດພາບເຄື່ອນໄຫວ"],"my":["လှုပ်ရှားပုံ ဆက်ပြပါ","လှုပ်ရှားပုံ ခဏရပ်ပါ"],"mn":["Хөдөлгөөнийг үргэлжлүүлэх","Хөдөлгөөнийг түр зогсоох"],"am":["እነማውን ቀጥል","እነማውን አቁም"],"cy":["Ailddechrau'r animeiddiad","Oedi'r animeiddiad"],"fa":["ادامه‌ی پویانمایی","توقف پویانمایی"],"ur":["اینیمیشن دوبارہ شروع کریں","اینیمیشن روکیں"],"ga":["Atosaigh an beochan","Cuir an beochan ar sos"],"mt":["Kompli l-animazzjoni","Waqqaf l-animazzjoni"],"lb":["Animatioun weiderféieren","Animatioun pausen"],"be":["Працягнуць анімацыю","Спыніць анімацыю"],"jv":["Terusake animasi","Setop animasi sedhela"],"zu":["Qhubeka nopopayi","Misa uphopayi"],"ha":["Ci gaba da motsin hoto","Dakatar da motsin hoto"],"so":["Sii wad animation-ka","Hakad animation-ka"],"tg":["Идомаи аниматсия","Таваққуфи аниматсия"],"ky":["Анимацияны улантуу","Анимацияны токтотуу"],"tk":["Animasiýany dowam etdir","Animasiýany duruz"],"ku":["Anîmasyonê bidomîne","Anîmasyonê rawestîne"],"yo":["Tẹ̀síwájú ìdárayá","Dá ìdárayá dúró"],"ig":["Gaa n’ihu na animashọn","Kwụsị animashọn nwa oge"],"mg":["Tohizo ny sary mihetsika","Ajanony ny sary mihetsika"],"sn":["Enderera mberi neanimeshini","Mira kwenguva neanimeshini"],"xh":["Qhubeka nopopayi","Misa okwethutyana upopayi"],"ny":["Pitirizani makanema","Imitsani makanema"],"ceb":["Ipadayon ang animasyon","Ihunong ang animasyon"],"ht":["Kontinye animasyon an","Mete animasyon an sou poz"],"mi":["Haere tonu te hākoritanga","Whakatārewa te hākoritanga"],"sm":["Faaauau le ata fa’agaoioi","Taofi le ata fa’agaoioi"],"st":["Tsoela pele ka animation","Emisa animation nakoana"],"rw":["Komeza animasiyo","Hagarika animasiyo mu gihe gito"],"om":["Animeeshinii itti fufi","Animeeshinii yeroo muraasaaf dhaabi"],"ti":["ኣኒሜሽን ቀጽል","ኣኒሜሽን ኣቋርጽ"],"eo":["Daŭrigi la animacion","Paŭzigi la animacion"],"co":["Cuntinuà l’animazione","Mette l’animazione in pausa"],"as":["এনিমেশ্বন অব্যাহত ৰাখক","এনিমেশ্বন বিৰতি দিয়ক"],"or":["ଆନିମେସନ୍ ଜାରି ରଖନ୍ତୁ","ଆନିମେସନ୍ ବିରତ କରନ୍ତୁ"],"ps":["انیمیشن دوام ورکړئ","انیمیشن ودروئ"],"sd":["اينيميشن جاري رکو","اينيميشن روڪيو"],"fy":["Animaasje trochsette","Animaasje skoftsje stopje"],"gd":["Lean air adhart leis a’ bheòthachadh","Cuir am beòthachadh na stad"],"tt":["Анимацияне дәвам итү","Анимацияне туктату"],"ln":["Kokoba animasyon","Kotelemisa animasyon"],"wo":["Kontine animasiyoŋ bi","Taxawal animasiyoŋ bi"],"ak":["Toa animeeshon no so","Gyae animeeshon no mmere tiawa bi"],"bho":["एनिमेशन जारी राखीं","एनिमेशन रोकीं"],"mai":["एनिमेशन जारी राखू","एनिमेशन रोकू"],"ug":["ئانىماتسىيەنى داۋاملاشتۇرۇش","ئانىماتسىيەنى توختىتىش"],"yi":["פֿאָרזעצן די אַנימאַציע","האַלט אָפּ די אַנימאַציע"],"qu":["Animacionta qatichiy","Animacionta tiyachiy"],"gn":["Emoñepyrũjey animación","Emombyta animación"],"tn":["Tswelela ka animation","Emisa animation"],"lg":["Weyongereyo animation","Lekawo animation"],"bm":["Animasiyɔn kɔrɔta","Animasiyɔn jɔ"],"ba":["Анимацияны дауам итеү","Анимацияны туҡтатыу"],"ckb":["ئانیمەیشنەکە بەردەوام بکە","ئانیمەیشنەکە بوەستێنە"],"dv":["އެނިމޭޝަން ކުރިއަށް ގެންދަވާ","އެނިމޭޝަން ހުއްޓުވާ"],"bo":["འགུལ་རིས་མུ་མཐུད་པ།","འགུལ་རིས་མཚམས་འཇོག"],"sa":["चलचित्रं प्रवर्तयतु","चलचित्रं विरमतु"],"fo":["Halt fram við teknimyndini","Set teknimyndina á pausu"],"ay":["Animación sarantayaña","Animación sayt’ayaña"],"kok":["ॲनिमेशन चालू दवरात","ॲनिमेशन थांबयात"],"haw":["E hoʻomau i ka animation","E hoʻomaha i ka animation"],"ts":["Yisa emahlweni animation","Yimisa animation"],"ee":["Yi edzi kple animation la","Tɔ animation la"],"nn":["Hald fram animasjonen","Stopp animasjonen"],"br":["Kenderc’hel an animadur","Ehanañ an animadur"],"oc":["Contunhar l’animacion","Metre en pausa l’animacion"],"sc":["Sighi s’animatzione","Firma s’animatzione"],"rn":["Komeza animation","Hagarika animation"],"kg":["Tula ngolo na animation","Telama na animation"],"cv":["Анимацие малалла тӑсас","Анимацие чарас"],"os":["Анимаци дарддæр кæнын","Анимаци сæвæрын"],"ce":["Анимаци кхин а лета","Анимаци сацо"],"ve":["Bvela phanḓa na animation","Imisa animation"]};
  function updateMotion() {
    button.setAttribute('aria-pressed', String(paused));
    const locale = document.documentElement.lang.toLowerCase();
    const labels = motionLabels[locale] || motionLabels[locale.split('-')[0]] || motionLabels.fr;
    button.textContent = labels[paused ? 0 : 1];
    if (paused && request) { cancelAnimationFrame(request); request = 0; lastTick = 0; }
    if (!paused && !document.hidden && !request) request = requestAnimationFrame(tick);
  }

  button.addEventListener('click', () => { paused = !paused; updateMotion(); });
  reducedMotion.addEventListener('change', () => { paused = reducedMotion.matches; updateMotion(); });
  document.addEventListener('visibilitychange', updateMotion);
  let resizeTimer;
  addEventListener('resize', () => { clearTimeout(resizeTimer); resizeTimer = setTimeout(resize, 120); });
  asset('dragon-flight-smooth.webp').then(image => { dragon = image; drawDragons(elapsed); }).catch(() => {});
  document.fonts.ready.then(resize);
  updateMotion();
})();
