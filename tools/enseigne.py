#!/usr/bin/env python3
"""Actualise uniquement les textes visibles des accueils et leurs libellés."""
from html import unescape
import json
from pathlib import Path
import re

TEXTES = json.loads(Path(__file__).with_name("enseigne_textes.json").read_text(encoding="utf-8"))
PROTEGE = re.compile(r"(<!--.*?-->|<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)", re.S | re.I)


def transform(html, lang):
    """Les textes sources exacts évitent de toucher aux autres emplois, dont Factoreo."""
    debut = html.index("<body")
    fin = html.index("</body>", debut)
    morceaux = PROTEGE.split(html[debut:fin])
    for i in range(0, len(morceaux), 2):
        for ancien, nouveau in TEXTES[lang].items():
            if nouveau:
                morceaux[i] = morceaux[i].replace(ancien, nouveau)
            else:
                # Retirer aussi la ligne du lieu lorsque le pied de page est indenté.
                motif = r"(?m)^[ \t]*" + re.escape(ancien) + r"[ \t]*\r*\n"
                morceaux[i] = re.sub(motif, "", morceaux[i]).replace(ancien, "")
    return accorder_faq(html[:debut] + "".join(morceaux) + html[fin:])


def accorder_faq(html):
    """Google exige que la FAQ balisée dise la même chose que la FAQ visible."""
    visibles = {_texte(q): _texte(r) for q, r in re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", html, re.S)}

    def corriger(bloc):
        donnees = json.loads(bloc[2])
        if donnees.get("@type") != "FAQPage":
            return bloc[0]
        brut = bloc[2]
        for question in donnees["mainEntity"]:
            visible = visibles.get(_texte(question["name"]))
            ancien = question["acceptedAnswer"]["text"]
            if visible and visible != _texte(ancien):
                for ascii_ in (False, True):
                    avant = json.dumps(ancien, ensure_ascii=ascii_)
                    if avant in brut:
                        brut = brut.replace(avant, json.dumps(visible, ensure_ascii=ascii_))
                        break
        return bloc[1] + brut + bloc[3]

    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', corriger, html, flags=re.S)


def _texte(html):
    return " ".join(unescape(re.sub(r"<[^>]+>", "", html)).split())


def main():
    from genres import LANG_DIR, ROOT

    if TEXTES.keys() != LANG_DIR.keys():
        raise ValueError(TEXTES.keys() ^ LANG_DIR.keys())
    changements = 0
    for lang, dossier in LANG_DIR.items():
        chemin = ROOT / dossier / "index.html"
        avant = chemin.read_bytes().decode("utf-8")
        apres = transform(avant, lang)
        if apres != avant:
            chemin.write_bytes(apres.encode("utf-8"))
            changements += 1
    print(f"{len(LANG_DIR)} accueils, {changements} modifiés")


if __name__ == "__main__":
    main()
