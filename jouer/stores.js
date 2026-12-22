/* Bouton « jeu complet gratuit » sur les écrans de jeu web : amène les joueurs vers l'App Store / Google Play.
   Une seule boutique selon le téléphone (iPhone → App Store, Android → Google Play), les deux sur ordinateur.
   Les clics sont comptés par /analytics.js (sans cookies). */
(() => {
  'use strict';
  const s = document.currentScript;
  const ios = s.dataset.ios, play = s.dataset.play, jeu = s.dataset.jeu;
  const ua = navigator.userAgent || '';
  const surIphone = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  const surAndroid = /Android/.test(ua);
  const fr = /^fr/i.test(navigator.language || '');
  const liens = [];
  if (ios && !surAndroid) liens.push(['App Store', 'https://apps.apple.com/app/' + ios + '?pt=129524141&ct=site-jouer-' + jeu + '&mt=8']);
  if (play && !surIphone) liens.push(['Google Play', 'https://play.google.com/store/apps/details?id=' + play
    + '&referrer=utm_source%3Dcontegames.com%26utm_medium%3Dsite%26utm_campaign%3Dsite-jouer-' + jeu]);
  if (!liens.length) return;

  const css = document.createElement('style');
  css.textContent = '#cg-stores{position:fixed;left:50%;bottom:calc(10px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:50;'
    + 'display:flex;align-items:center;gap:8px;padding:6px 8px 6px 14px;border-radius:999px;border:2px solid #e8b04a;'
    + 'background:linear-gradient(180deg,rgba(58,24,92,.94),rgba(20,10,40,.94));box-shadow:0 0 18px rgba(170,90,255,.55),0 4px 14px rgba(0,0,0,.6);'
    + 'font:600 14px Georgia,serif;color:#f6efdc;white-space:nowrap;max-width:calc(100vw - 16px)}'
    + '#cg-stores a{color:#2a1503;text-decoration:none;padding:6px 12px;border-radius:999px;'
    + 'background:linear-gradient(180deg,#ffe49a,#e8b04a 55%,#b9781f);border:1px solid #fff2c4;font-weight:700}'
    + '#cg-stores button{background:none;border:0;color:#f6efdc;font-size:18px;line-height:1;cursor:pointer;padding:2px 6px}'
    + '@media (max-width:420px){#cg-stores{font-size:12px;gap:6px}#cg-stores a{padding:5px 9px}}';
  document.head.appendChild(css);

  const barre = document.createElement('div');
  barre.id = 'cg-stores';
  const t = document.createElement('span');
  t.textContent = fr ? 'Jeu complet gratuit' : 'Full game, free';
  barre.appendChild(t);
  for (const [nom, url] of liens) {
    const a = document.createElement('a');
    a.href = url; a.target = '_blank'; a.rel = 'noopener'; a.textContent = nom;
    barre.appendChild(a);
  }
  const x = document.createElement('button');
  x.type = 'button'; x.textContent = '×'; x.setAttribute('aria-label', fr ? 'Fermer' : 'Close');
  x.addEventListener('click', () => barre.remove());
  barre.appendChild(x);
  // Arrive après 15 s de jeu pour ne pas gêner le chargement ni le premier niveau.
  setTimeout(() => document.body.appendChild(barre), 15000);
})();
