import sys
sys.path.insert(0, "tools")
import sortie_appstore as sa, google_play as gp
from pathlib import Path
ROOT = Path(".").resolve()
IOS = [("manoirdesobjetsperdus", "Le Manoir des Objets Perdus", "6846708684"),
       ("corsairesarchipel", "Les Corsaires de l’Archipel", "6846421206"),
       ("horlogerdesetoiles", "L’Horloger des Étoiles", "6846708740")]
for folder, name, app_id in IOS:
    for code in ("fr", "en"):
        sa.release_page(code, folder, name, app_id)
        sa.release_home(code, folder, name, app_id)
GP = [("manoirdesobjetsperdus/", "id6846708684", "com.contegames.manoirdesobjetsperdus", "Le Manoir des Objets Perdus"),
      ("aeronebula/", None, "com.contegames.aeronebula", "AÉRO-NÉBULA"),
      ("anouchkapoulevolante/", None, "com.contegames.anouchkapoulevolante", "Anouchka, la Poule Volante"),
      ("archeologuedesbrumes/", None, "com.contegames.archeologuedesbrumes", "L'Archéologue des Brumes", "L’Archéologue des Brumes"),
      ("marinaliseusecartes/", None, "com.contegames.marinaliseusecartes", "Marina, Liseuse de Cartes"),
      ("solitaireroyal/", None, "com.contegames.solitaireroyal", "Solitaire Royal"),
      ("ringlegends/", None, "com.contegames.ringlegends", "Ring Legends : Boxe"),
      ("strikeclub/", None, "com.contegames.strikeclub", "Strike Club : Bowling 3D"),
      ("tetesenfolie/", None, "com.contegames.tetesenfolie", "Têtes en Folie !")]
n = 0
for folder, app_id, package, name, *tn in GP:
    for code in ("", "en"):
        base = ROOT / code if code else ROOT
        for page in (base / "index.html", base / folder / "index.html"):
            n += gp.process_soon(page, folder, package, name) if app_id is None else gp.process(page, app_id, package, name, *tn)
print("gp", n)
