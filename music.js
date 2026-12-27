/* Musique du site « Le Royaume s'éveille », jouée en continu d'une page à l'autre.
   À chaque changement de page, on retient où en était le morceau (dans la session du navigateur,
   rien n'est envoyé) et la page suivante reprend au même endroit au lieu de recommencer au début.
   Pas de bouton : la musique se lance seule, ou au premier geste du visiteur si le navigateur l'exige.
   Elle se met en pause quand le visiteur lance une vidéo YouTube de la page, et reprend au clic suivant. */
(() => {
  'use strict';
  if (window.__conteMusique) return;
  window.__conteMusique = true;

  const SRC = '/assets/musique/le-royaume-s-eveille.mp3?v=2';
  const KEY = 'conte-musique';
  const VOLUME = 0.7;
  const MAX_ABSENCE = 30 * 60 * 1000; // au-delà de 30 min sans visite, on repart du début

  let audio = document.getElementById('site-music');
  if (!audio) {
    audio = document.createElement('audio');
    audio.id = 'site-music';
    audio.src = SRC;
    audio.loop = true;
    document.body.appendChild(audio);
  }
  audio.preload = 'auto';

  // Où reprendre : la position retenue + le temps passé à charger la page suivante.
  function savedPosition() {
    try {
      const s = JSON.parse(sessionStorage.getItem(KEY) || 'null');
      if (!s || typeof s.t !== 'number') return 0;
      const away = Date.now() - s.at;
      if (away < 0 || away > MAX_ABSENCE) return 0;
      return s.t + away / 1000;
    } catch { return 0; }
  }

  function save() {
    if (!audio.duration || audio.currentTime <= 0) return;
    try { sessionStorage.setItem(KEY, JSON.stringify({t: audio.currentTime, at: Date.now()})); } catch { /* navigation privée */ }
  }

  function seek() {
    const pos = savedPosition();
    if (!pos) return;
    const apply = () => {
      const d = audio.duration;
      if (d && isFinite(d)) audio.currentTime = pos % d;
    };
    if (audio.readyState >= 1) apply();
    else audio.addEventListener('loadedmetadata', apply, {once: true});
  }

  let videoPause = false;
  function start() {
    if (videoPause) return Promise.resolve(true);
    if (!audio.paused) return Promise.resolve(true);
    audio.volume = VOLUME;
    return audio.play().then(() => true, () => false);
  }

  // Les navigateurs bloquent parfois le son avant toute action du visiteur :
  // on essaie tout de suite, sinon la musique démarre au premier geste.
  const gestures = ['pointerdown', 'click', 'touchstart', 'touchend', 'keydown', 'wheel', 'scroll'];
  function onGesture() {
    start().then((ok) => { if (ok) gestures.forEach((g) => removeEventListener(g, onGesture, true)); });
  }
  function begin() {
    seek();
    start().then((ok) => {
      if (!ok) gestures.forEach((g) => addEventListener(g, onGesture, {capture: true, passive: true}));
    });
  }
  begin();

  // On retient la position régulièrement et juste avant de quitter la page.
  setInterval(() => { if (!audio.paused) save(); }, 1000);
  addEventListener('pagehide', save);
  addEventListener('beforeunload', save);

  // Retour arrière (page gardée en mémoire par le navigateur) : on se recale sur la position retenue.
  addEventListener('pageshow', (e) => { if (e.persisted) { audio.pause(); begin(); } });

  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { save(); audio.pause(); }
    else if (!videoPause) { seek(); audio.play().catch(() => {}); }
  });

  // Vidéo YouTube : cliquer dedans fait perdre le focus à la page -> on coupe la musique.
  addEventListener('blur', () => {
    setTimeout(() => {
      const el = document.activeElement;
      if (el && el.tagName === 'IFRAME' && /youtube/.test(el.src || '')) {
        videoPause = true;
        save();
        audio.pause();
      }
    }, 0);
  });
  document.addEventListener('pointerdown', () => {
    if (!videoPause) return;
    videoPause = false;
    start();
  }, true);
})();
