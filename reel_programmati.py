"""Pubblica su Instagram (Reel nel feed) i reel di reel-programmati/calendario.json
il cui giorno e' oggi o gia' passato e che non sono ancora usciti. Uno per volta."""
import json, sys
from datetime import date
from pathlib import Path
import cercocasa_social as cs

CAL = Path(__file__).resolve().parent / "reel-programmati" / "calendario.json"
prova = "--prova" in sys.argv
voci = json.loads(CAL.read_text())
oggi = date.today().isoformat()
da_fare = [v for v in voci if not v.get("pubblicato") and v["data"] <= oggi]
if not da_fare:
    cs.log("Nessun reel da pubblicare oggi")
    sys.exit(0)
v = da_fare[0]
video = CAL.parent / v["video"]
cs.log("Reel di oggi:", v["video"])
if prova:
    cs.log("PROVA: non pubblico")
    sys.exit(0)
ris = cs.pubblica_instagram(str(video), v["testo"])
v["pubblicato"] = str(ris or "") or oggi
CAL.write_text(json.dumps(voci, ensure_ascii=False, indent=2) + "\n")
cs.log("Fatto:", ris)
