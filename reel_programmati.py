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


def pubblica_tiktok_ia(video, testo, ia):
    """TikTok tramite Zernio; ia=True attiva l'etichetta 'contenuto generato con IA' di TikTok"""
    originale = cs.HTTP.post
    def post_ia(url, *a, **kw):
        j = kw.get("json")
        if ia and isinstance(j, dict) and "tiktokSettings" in j:
            j["tiktokSettings"]["video_made_with_ai"] = True
        return originale(url, *a, **kw)
    cs.HTTP.post = post_ia
    try:
        return cs.pubblica_tiktok(video, testo)
    finally:
        cs.HTTP.post = originale


def testo_tiktok(testo):
    """descrizione piu' corta per TikTok: prime righe + sito + hashtag"""
    righe = [r for r in testo.split("\n") if r.strip() and not r.startswith("📍")]
    hashtag = [r for r in righe if r.startswith("#")]
    corpo = [r for r in righe if not r.startswith("#")][:4]
    if not any("cercocasaumbria.it" in r for r in corpo):
        corpo.append("🏡 Tutti gli annunci: www.cercocasaumbria.it")
    return ("\n".join(corpo) + "\n\n" + " ".join(hashtag))[:2000]


prova = "--prova" in sys.argv
voci = json.loads(CAL.read_text())
# Alvaro (3/12): nelle didascalie non deve mai esserci la riga sull'avatar IA
for _v in voci:
    if _v.get("testo"):
        _v["testo"] = "\n".join(r for r in _v["testo"].split("\n") if "avatar IA" not in r).rstrip()
oggi = date.today().isoformat()
da_fare = [v for v in voci if not v.get("pubblicato") and not v.get("in_attesa") and v["data"] <= oggi]  # in_attesa: aspetta l'ok di Alvaro
# TikTok: solo i reel (non i caroselli), dal 3 dicembre in poi, uno al giorno
da_tiktok = [v for v in voci if v.get("video") and not v.get("immagini") and not v.get("tiktok") and not v.get("in_attesa")
             and "2026-12-03" <= v["data"] <= oggi]
# Facebook: solo i reel con "su_facebook": true nel calendario, uno per volta
da_facebook = [v for v in voci if v.get("su_facebook") and v.get("video") and not v.get("facebook") and not v.get("in_attesa")
               and v["data"] <= oggi]
cambiato = False

if da_fare:
    v = da_fare[0]
    cs.log("Instagram, contenuto di oggi:", v.get("video") or v.get("titolo"))
    if prova:
        cs.log("PROVA: non pubblico su Instagram")
    else:
        if v.get("immagini"):
            ris = pubblica_carosello(v["immagini"], v["testo"])
        else:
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
        cambiato = True
        cs.log("Instagram fatto:", ris)
else:
    cs.log("Instagram: niente da pubblicare oggi")

if da_tiktok and os.environ.get("ZERNIO_KEY"):
    t = da_tiktok[-1] if da_tiktok[-1]["data"] == oggi else da_tiktok[0]
    ia = ("avatar" in t["video"]) or t["video"].startswith("annuncio-")
    cs.log("TikTok:", t["video"], "etichetta IA" if ia else "")
    if prova:
        cs.log("PROVA: non pubblico su TikTok")
    else:
        try:
            os.environ["TIKTOK_COPERTINA_MS"] = str(t.get("copertina_ms", 1500))
            r = pubblica_tiktok_ia(str(CAL.parent / t["video"]), testo_tiktok(t["testo"]), ia)
            t["tiktok"] = str(r or "ok"); cambiato = True
            cs.log("TikTok fatto:", r)
        except Exception as e:
            cs.log("TikTok ERRORE:", e)

if da_facebook:
    f = da_facebook[0]
    cs.log("Facebook:", f["video"])
    if prova:
        cs.log("PROVA: non pubblico su Facebook")
    else:
        try:
            r = cs.pubblica_facebook(str(CAL.parent / f["video"]), f["testo"])
            if r:
                f["facebook"] = str(r); cambiato = True
                cs.log("Facebook fatto:", r)
        except Exception as e:
            cs.log("Facebook ERRORE:", e)

if cambiato:
    CAL.write_text(json.dumps(voci, ensure_ascii=False, indent=2) + "\n")
