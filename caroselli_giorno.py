"""Caroselli di consigli (stile Immobiliare.it Mutui): uno al giorno, alle 20:07.
Legge caroselli-giorno/calendario.json e pubblica il primo contenuto con data di oggi o passata:
- Instagram: carosello (immagini 1080x1350)
- Facebook: post con piu' foto sulla Pagina
- TikTok: video a scorrimento 9:16 (campo "video"), via Zernio
Ogni social e' segnato a parte nel calendario: se uno fallisce, il giro dopo riprova solo quello.
Prova senza pubblicare: python caroselli_giorno.py --prova"""
import json, os, sys, time
from datetime import date
from pathlib import Path
import cercocasa_social as cs

QUI = Path(__file__).resolve().parent
CAL = QUI / "caroselli-giorno" / "calendario.json"


def url_raw(rel):
    repo = os.environ.get("GITHUB_REPOSITORY", "felcetti1965-byte/cercocasa-social")
    return f"https://raw.githubusercontent.com/{repo}/main/caroselli-giorno/{rel}"


def instagram(v):
    ig, token = os.environ.get("IG_USER_ID"), os.environ.get("IG_TOKEN")
    if not (ig and token):
        raise RuntimeError("Instagram: chiavi non configurate")
    figli = []
    for img in v["immagini"][:10]:
        r = cs.HTTP.post(f"{cs.GRAPH}/{ig}/media", data={"image_url": url_raw(img),
                         "is_carousel_item": "true", "access_token": token}, timeout=60)
        if r.status_code >= 400:
            raise RuntimeError(f"immagine {img} rifiutata: {r.text[:300]}")
        figli.append(r.json()["id"])
        time.sleep(1)
    r = cs.HTTP.post(f"{cs.GRAPH}/{ig}/media", data={"media_type": "CAROUSEL", "children": ",".join(figli),
                     "caption": v["testo"], "access_token": token}, timeout=60)
    if r.status_code >= 400:
        raise RuntimeError(f"carosello rifiutato: {r.text[:300]}")
    return cs.attendi_e_pubblica_ig(ig, r.json()["id"], token)


def facebook(v):
    pagina, token = os.environ.get("FB_PAGE_ID"), os.environ.get("FB_PAGE_TOKEN") or os.environ.get("IG_TOKEN")
    if not (pagina and token):
        raise RuntimeError("Facebook: chiavi non configurate")
    r = cs.HTTP.get(f"{cs.GRAPH}/{pagina}", params={"fields": "access_token", "access_token": token}, timeout=30)
    if r.ok and r.json().get("access_token"):
        token = r.json()["access_token"]
    foto = []
    for img in v["immagini"][:10]:
        r = cs.HTTP.post(f"{cs.GRAPH}/{pagina}/photos", data={"url": url_raw(img), "published": "false",
                         "access_token": token}, timeout=120)
        if r.status_code >= 400:
            raise RuntimeError(f"foto {img} rifiutata: {r.text[:300]}")
        foto.append(r.json()["id"])
    dati = {"message": v.get("testo_facebook") or v["testo"], "access_token": token}
    for n, fid in enumerate(foto):
        dati[f"attached_media[{n}]"] = json.dumps({"media_fbid": fid})
    r = cs.HTTP.post(f"{cs.GRAPH}/{pagina}/feed", data=dati, timeout=120)
    if r.status_code >= 400:
        raise RuntimeError(f"post Facebook rifiutato: {r.text[:300]}")
    return r.json().get("id")


def testo_tiktok(testo):
    righe = [r for r in testo.split("\n") if r.strip()]
    hashtag = [r for r in righe if r.startswith("#")]
    corpo = [r.replace("link in bio", "www.cercocasaumbria.it") for r in righe if not r.startswith("#")]
    scelte = corpo[:2] + [r for r in corpo[2:] if r.startswith("👉")]
    return ("\n".join(scelte) + "\n🏡 Tutti gli annunci: www.cercocasaumbria.it\n\n" + " ".join(hashtag))[:2200]


def tiktok(v):
    if not os.environ.get("ZERNIO_KEY"):
        raise RuntimeError("TikTok: ZERNIO_KEY non configurata")
    os.environ["TIKTOK_COPERTINA_MS"] = "500"
    return cs.pubblica_tiktok(str(CAL.parent / v["video"]), testo_tiktok(v["testo"]))


prova = "--prova" in sys.argv
voci = json.loads(CAL.read_text())
oggi = date.today().isoformat()
cambiato = False
for social, funzione in (("instagram", instagram), ("facebook", facebook), ("tiktok", tiktok)):
    da_fare = [v for v in voci if not v.get(social) and v["data"] <= oggi]
    if not da_fare:
        cs.log(f"{social}: niente da pubblicare oggi")
        continue
    v = da_fare[0]
    cs.log(f"{social}: {v['data']} {v['titolo']}")
    if prova:
        cs.log(f"PROVA: non pubblico su {social}")
        continue
    try:
        v[social] = str(funzione(v) or "ok")
        cambiato = True
        cs.log(f"{social} fatto:", v[social])
    except Exception as e:
        cs.log(f"{social} ERRORE:", e)

if cambiato:
    CAL.write_text(json.dumps(voci, ensure_ascii=False, indent=2) + "\n")
