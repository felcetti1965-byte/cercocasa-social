"""Pubblica su Instagram (nel feed) i contenuti di reel-programmati/calendario.json
il cui giorno e' oggi o gia' passato e che non sono ancora usciti. Uno per volta.
Tipi: reel (campo "video") oppure carosello (campo "immagini": elenco di jpg 1080x1350, max 10)."""
import json, os, sys, time
from datetime import date
from pathlib import Path
import cercocasa_social as cs

CAL = Path(__file__).resolve().parent / "reel-programmati" / "calendario.json"


def url_raw(percorso):
    repo = os.environ.get("GITHUB_REPOSITORY", "felcetti1965-byte/cercocasa-social")
    rel = Path(percorso).resolve().relative_to(Path(__file__).resolve().parent).as_posix()
    return f"https://raw.githubusercontent.com/{repo}/main/{rel}"


def pubblica_carosello(immagini, testo):
    ig, token = os.environ.get("IG_USER_ID"), os.environ.get("IG_TOKEN")
    if not (ig and token):
        raise RuntimeError("Instagram: chiavi non configurate")
    figli = []
    for img in immagini[:10]:
        r = cs.HTTP.post(f"{cs.GRAPH}/{ig}/media", data={"image_url": url_raw(CAL.parent / img),
                         "is_carousel_item": "true", "access_token": token}, timeout=60)
        if r.status_code >= 400:
            raise RuntimeError(f"immagine {img} rifiutata: {r.text[:300]}")
        figli.append(r.json()["id"])
        time.sleep(1)
    r = cs.HTTP.post(f"{cs.GRAPH}/{ig}/media", data={"media_type": "CAROUSEL", "children": ",".join(figli),
                     "caption": testo, "access_token": token}, timeout=60)
    if r.status_code >= 400:
        raise RuntimeError(f"carosello rifiutato: {r.text[:300]}")
    return cs.attendi_e_pubblica_ig(ig, r.json()["id"], token)


prova = "--prova" in sys.argv
voci = json.loads(CAL.read_text())
oggi = date.today().isoformat()
da_fare = [v for v in voci if not v.get("pubblicato") and v["data"] <= oggi]
if not da_fare:
    cs.log("Niente da pubblicare oggi")
    sys.exit(0)
v = da_fare[0]
cs.log("Contenuto di oggi:", v.get("video") or v.get("titolo") or v.get("immagini", ["?"])[0])
if prova:
    if v.get("immagini"):
        for img in v["immagini"]:
            assert (CAL.parent / img).exists(), img
        cs.log("PROVA: carosello di", len(v["immagini"]), "immagini, file presenti")
    cs.log("PROVA: non pubblico")
    sys.exit(0)
if v.get("immagini"):
    ris = pubblica_carosello(v["immagini"], v["testo"])
else:
    # copertina: fotogramma a 1,5 s (non il primo, che può essere nero)
    originale = cs.HTTP.post
    def post_copertina(url, *a, **kw):
        d = kw.get("data")
        if isinstance(d, dict) and d.get("media_type") == "REELS":
            d["thumb_offset"] = str(v.get("copertina_ms", 1500))
        return originale(url, *a, **kw)
    cs.HTTP.post = post_copertina
    try:
        ris = cs.pubblica_instagram(str(CAL.parent / v["video"]), v["testo"])
    finally:
        cs.HTTP.post = originale
v["pubblicato"] = str(ris or "") or oggi
CAL.write_text(json.dumps(voci, ensure_ascii=False, indent=2) + "\n")
cs.log("Fatto:", ris)
