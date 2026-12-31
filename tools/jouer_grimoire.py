#!/usr/bin/env python3
"""Habillage « Grand grimoire » de la page /jouer/ (idempotent).

- remplace la feuille de style intégrée par le style parchemin du nouvel accueil ;
- met les cartes dans une grille de vignettes (<div class="grille">…</div><!--/grille-->) ;
- vignette carrée : l'icône assets/<jeu>-icone.jpg pour chaque jeu ;
- recompte les jeux dans l'intro et la meta description.
Mêmes adresses, mêmes textes de jeux. À relancer après tools/jouer_boutons.py.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "jouer" / "index.html"

STYLE = """<style>
@font-face{font-family:"Cormorant SC";src:url("/assets/cormorant-sc.woff2") format("woff2");font-display:swap;font-weight:500 700}
:root{--encre:#3a2010;--or:#9a6a1c;--filet:#c79a45;--creme:#fffaf0}
body{margin:0;background:linear-gradient(rgba(246,236,214,.82),rgba(246,236,214,.82)),#f6ecd6 url("/assets/parchment-texture.webp") center top/1100px auto repeat;color:var(--encre);font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.barre{background:rgba(255,248,232,.94);border-bottom:3px double var(--filet)}
.barre div{max-width:1240px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
.barre a{color:var(--encre);text-decoration:none;font-weight:600}
.barre .marque{font:700 1.45rem/1.1 "Cormorant SC",Georgia,serif}
main{max-width:1280px;margin:0 auto;padding:36px 20px 60px}
h1{max-width:640px;margin:0 0 12px;font:700 clamp(2.1rem,5vw,3.4rem)/1.05 "Cormorant SC",Georgia,serif;color:var(--encre)}
main>p,.haut p{max-width:620px;margin:0 0 10px;color:#5a3a1e}
.haut{margin:-36px -20px 0;padding:56px 20px 48px;border-bottom:3px double var(--filet);background:linear-gradient(90deg,rgba(246,236,214,.97) 0%,rgba(246,236,214,.9) 40%,rgba(246,236,214,0) 72%),url("/assets/studio-hero-medieval.webp") right center/cover no-repeat}
.haut-in{max-width:1240px;margin:0 auto}
@media (max-width:720px){.haut{background:linear-gradient(180deg,rgba(246,236,214,0) 0,rgba(246,236,214,.6) 150px,#f6ecd6 230px),url("/assets/studio-hero-medieval.webp") center top/auto 260px no-repeat;padding-top:210px}}
.grille{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:20px;margin-top:28px}
article{display:flex;flex-direction:column;gap:10px;background:var(--creme);border:1px solid #e4cf9f;border-radius:18px;padding:16px;box-shadow:0 0 0 3px rgba(199,154,69,.25),0 10px 22px rgba(70,40,10,.12)}
article img{width:100%;height:auto;aspect-ratio:1;object-fit:cover;border-radius:22px;box-shadow:0 0 0 3px #e9cf8f,0 0 0 5px #8a5c1a}
article div{display:flex;flex-direction:column;gap:8px}
article h2{margin:4px 0 0;font:700 1.45rem/1.15 "Cormorant SC",Georgia,serif;color:var(--encre)}
article p{margin:0;font-size:.95rem}
article p[lang=en],article p:has(strong){font-size:.85rem;color:#6e4a26}
.jouer{display:inline-flex;align-items:center;min-height:44px;padding:8px 20px;border-radius:10px;background:var(--encre);color:#fff4dc;font-weight:700;text-decoration:none}
.jouer:hover{background:#5e3a0c}
.stores{font-size:.85rem;color:#6e4a26}
.store{display:inline-flex;align-items:center;min-height:40px;margin:6px 6px 0 0;padding:4px 12px;border:1.5px solid #b98a3e;border-radius:10px;color:var(--encre);text-decoration:none;font-weight:600;background:#fff}
a{color:var(--or)}
@media (max-width:520px){main{padding:24px 14px 48px}.haut{margin:-24px -14px 0}.grille{grid-template-columns:1fr 1fr;gap:12px}article{padding:10px;gap:6px}article h2{font-size:1.1rem}article p{font-size:.82rem}article p[lang=en],article p:has(strong){display:none}.jouer{padding:6px 12px;font-size:.85rem}.store{font-size:.75rem;padding:2px 8px;min-height:36px}}
</style>"""

BARRE = ('<header class="barre"><div><a class="marque" href="/">Conte Games Studio</a>'
         '<a href="/">← Tous les jeux</a></div></header>')

def main():
    html = PATH.read_text(encoding="utf-8")
    html = re.sub(r"<style>.*?</style>", STYLE, html, count=1, flags=re.S)
    if 'class="barre"' not in html:
        html = html.replace("<body>\n", "<body>\n" + BARRE + "\n", 1)
    if '<section class="haut">' not in html:
        a = html.index("<h1>"); z = html.index("<div class=\"grille\">") if '<div class="grille">' in html else html.index("<article")
        html = html[:a] + '<section class="haut"><div class="haut-in">\n' + html[a:z].rstrip() + "\n</div></section>\n" + html[z:]
    if '<div class="grille">' not in html:
        first = html.index("<article")
        last = html.rindex("</article>") + len("</article>")
        html = html[:first] + '<div class="grille">\n' + html[first:last] + "\n</div><!--/grille-->" + html[last:]
    html = re.sub(r'<article id="([a-z0-9]+)">\n<img src="[^"]+"([^>]*?) width="\d+" height="\d+"',
                  lambda m: f'<article id="{m.group(1)}">\n<img src="/assets/{m.group(1)}-icone.jpg"{m.group(2)} width="220" height="220"', html)
    n = html.count("<article ")
    html = re.sub(r"<p>\d+ (?:casse-têtes|jeux) de Conte Games Studio", f"<p>{n} jeux de Conte Games Studio", html)
    html = re.sub(r'content="\d+ (?:casse-têtes|jeux) gratuits à jouer', f'content="{n} jeux gratuits à jouer', html)
    html = html.replace("Free puzzle games by Conte Games Studio", "Free games by Conte Games Studio")
    html = html.replace("Free puzzle games to play online", "Free games to play online")
    PATH.write_text(html, encoding="utf-8")
    print("jouer:", n, "jeux")

if __name__ == "__main__":
    main()
