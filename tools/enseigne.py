#!/usr/bin/env python3
"""Actualise uniquement les textes visibles des accueils et leurs libellés."""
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
    return html[:debut] + "".join(morceaux) + html[fin:]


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
