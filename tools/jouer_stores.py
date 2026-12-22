"""Ajoute aux écrans de jeu web (/jouer/<jeu>/) le compteur de visites et le bouton « jeu complet gratuit »
vers l'App Store / Google Play (jouer/stores.js). Idempotent : relancer après l'ajout d'un jeu web.
Les identifiants sont lus sur la page du jeu (/<jeu>/index.html), donc un jeu pas encore public n'a pas de bouton."""
import pathlib, re

RACINE = pathlib.Path(__file__).resolve().parent.parent
DEBUT, FIN = '<!--jouer-stores-->', '<!--/jouer-stores-->'

def bloc(jeu):
    page = (RACINE / jeu / 'index.html').read_text(encoding='utf-8')
    ios = re.search(r'href="https://apps\.apple\.com/app/(id\d+)', page)
    play = re.search(r'href="https://play\.google\.com/store/apps/details\?id=([\w.]+)', page)
    if not (ios or play):
        return ''
    attrs = f' data-jeu="{jeu}"'
    if ios: attrs += f' data-ios="{ios.group(1)}"'
    if play: attrs += f' data-play="{play.group(1)}"'
    # Le script vide marqué data-cg-language-suggest empêche analytics.js d'afficher la suggestion de langue par-dessus le jeu.
    return (f'{DEBUT}<script data-cg-language-suggest></script><script src="/analytics.js" defer></script>'
            f'<script src="/jouer/stores.js"{attrs}></script>{FIN}')

def main():
    for f in sorted(RACINE.glob('jouer/*/index.html')):
        jeu = f.parent.name
        html = f.read_text(encoding='utf-8')
        html = re.sub(re.escape(DEBUT) + '.*?' + re.escape(FIN) + r'\n?', '', html, flags=re.S)
        b = bloc(jeu)
        if b:
            html = html.replace('</body>', b + '\n</body>', 1)
        f.write_text(html, encoding='utf-8')
        print(jeu, 'ok' if b else 'pas de boutique')

if __name__ == '__main__':
    main()
