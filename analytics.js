/* Compteur de visites de contegames.com, sans cookies et sans données personnelles :
   on envoie seulement la page vue, la source (TikTok, Facebook…) et les clics vers l'App Store / Google Play.
   Aucun identifiant de visiteur n'est créé ni stocké, donc aucune fenêtre de consentement n'est nécessaire. */
(() => {
  'use strict';
  const ENDPOINT = 'https://contegames-stats.mieuxchaquejour.workers.dev/hit';

  const params = new URLSearchParams(location.search);
  const utm = params.get('utm_source')
    || (params.has('ttclid') ? 'tiktok' : '')
    || (params.has('fbclid') ? 'facebook' : '')
    || (params.has('gclid') ? 'google' : '');

  const send = (type, jeu) => {
    // Pour un clic vers un store, on ajoute le jeu cliqué après le chemin de la page (ex. « /@id6817739082 »).
    const body = JSON.stringify({p: location.pathname + (jeu ? '@' + jeu : ''), t: type, r: document.referrer, u: utm});
    try {
      if (navigator.sendBeacon && navigator.sendBeacon(ENDPOINT, new Blob([body], {type: 'text/plain'}))) return;
    } catch { /* on tente fetch */ }
    fetch(ENDPOINT, {method: 'POST', body, keepalive: true, headers: {'Content-Type': 'text/plain'}}).catch(() => {});
  };

  send('vue');

  document.addEventListener('click', (event) => {
    const anchor = event.target.closest?.('a[href]');
    if (!anchor) return;
    let url;
    try { url = new URL(anchor.href, location.href); } catch { return; }
    const host = url.hostname.toLowerCase();
    if (host === 'apps.apple.com') send('store_ios', (url.pathname.match(/id\d+/) || [''])[0]);
    else if (host === 'play.google.com' && url.pathname.startsWith('/store/apps/')) send('store_android', (url.searchParams.get('id') || '').slice(0, 60));
  }, {capture: true, passive: true});
})();


/* Charge la suggestion de langue/région sur toutes les pages qui utilisent analytics.js. */
(() => {
  'use strict';
  if (document.querySelector('script[data-cg-language-suggest]')) return;
  const script = document.createElement('script');
  script.src = '/language-suggest.js?v=1';
  script.defer = true;
  script.dataset.cgLanguageSuggest = '1';
  document.head.appendChild(script);
})();

/* Marque le système du téléphone (os-ios / os-android) : sur l'accueil, le jeu vedette ne garde alors
   que le bouton de la boutique de ce téléphone. Rien n'est envoyé ni stocké. */
(() => {
  'use strict';
  const ua = navigator.userAgent || '';
  const ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  if (ios) document.documentElement.classList.add('os-ios');
  else if (/Android/.test(ua)) document.documentElement.classList.add('os-android');
})();

/* Pages de jeu sur téléphone : quand le bouton « Télécharger » du jeu n'est plus à l'écran, une copie de ce bouton
   (celui de la boutique du téléphone, déjà traduit) reste en bas de l'écran. Rien n'est envoyé ni stocké. */
(() => {
  'use strict';
  const ua = navigator.userAgent || '';
  const ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  const android = /Android/.test(ua);
  if (!ios && !android) return;
  const start = () => {
    const sel = ios ? 'a.button-appstore[href*="apps.apple.com/app/id"]' : 'a.button-play[href*="play.google.com/store/apps/details"]';
    const boutons = [...document.querySelectorAll(sel)].filter((a) => !a.closest('header, footer, nav'));
    const appli = (a) => ios ? (a.href.match(/id\d+/) || [''])[0] : new URL(a.href).searchParams.get('id');
    // Seulement sur une page d'un seul jeu (pas sur l'accueil qui en montre plusieurs).
    if (!boutons.length || new Set(boutons.map(appli)).size !== 1) return;
    const copie = boutons[0].cloneNode(true);
    copie.removeAttribute('id');
    const barre = document.createElement('div');
    barre.id = 'cg-telecharger';
    barre.appendChild(copie);
    const css = document.createElement('style');
    css.textContent = '#cg-telecharger{position:fixed;left:50%;z-index:9998;transform:translate(-50%,160%);transition:transform .35s ease;'
      + 'filter:drop-shadow(0 0 14px rgba(170,90,255,.7)) drop-shadow(0 4px 10px rgba(0,0,0,.6));bottom:calc(12px + env(safe-area-inset-bottom))}'
      + '#cg-telecharger.visible{transform:translate(-50%,0)}#cg-telecharger a{margin:0}';
    document.head.appendChild(css);
    document.body.appendChild(barre);
    const visibles = new Set();
    const placer = () => {
      // Se place au-dessus de la suggestion de langue si elle est affichée.
      const langue = document.querySelector('.cg-language-suggestion');
      barre.style.bottom = langue ? `calc(${langue.offsetHeight + 24}px + env(safe-area-inset-bottom))` : '';
      barre.classList.toggle('visible', visibles.size === 0);
    };
    const obs = new IntersectionObserver((entrees) => {
      for (const e of entrees) e.isIntersecting ? visibles.add(e.target) : visibles.delete(e.target);
      placer();
    });
    boutons.forEach((b) => obs.observe(b));
    window.addEventListener('scroll', placer, {passive: true});
    document.addEventListener('click', () => setTimeout(placer, 50), {passive: true});
    setTimeout(placer, 1500);
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

/* Musique continue : chaque page du site charge la musique (si la page ne l'a pas déjà),
   pour qu'elle ne s'arrête plus quand on passe de l'accueil à la page d'un jeu. */
(() => {
  if (window.__conteMusique || document.querySelector('script[src*="music.js"]')) return;
  const s = document.createElement('script');
  s.src = '/music.js?v=4';
  s.defer = true;
  document.head.appendChild(s);
})();
