import json
import cercocasa_social as cs
import sei_post as sp
CITTA = ["perugia","terni","foligno","spoleto","citta-di-castello","gubbio","assisi","bastia-umbra","orvieto","narni","todi",
         "marsciano","umbertide","corciano","magione","gualdo-tadino","deruta","torgiano","castiglione-del-lago",
         "passignano-sul-trasimeno","amelia","trevi","montefalco","spello","norcia","cascia","panicale","citta-della-pieve",
         "san-gemini","acquasparta","massa-martana","bevagna","nocera-umbra","valfabbrica","tuoro-sul-trasimeno"]
ids, stat = [], {"pagine": {}, "errori": []}
for op in ("vendita", "affitto"):
    for c in CITTA:
        pag = f"/case-{op}/{c}/"
        try:
            sch = sp.leggi_elenco(op, pag)
            stat["pagine"][pag] = len(sch)
            for s in sch:
                if s["id"] and s["id"] not in ids: ids.append(s["id"])
        except Exception as e:
            stat["pagine"][pag] = str(e)[:80]
stat["ids"] = len(ids)
tutti = []
for i in ids:
    try:
        a = cs.leggi_annuncio(i)
        tutti.append(a)
    except Exception as e:
        stat["errori"].append(f"{i}: {str(e)[:80]}")
tutti.sort(key=lambda a: -len(a["foto"]))
stat["foto"] = [len(a["foto"]) for a in tutti]
json.dump({"stat": stat, "annunci": [a for a in tutti if len(a["foto"]) >= 20][:80]}, open("annunci20.json", "w"), ensure_ascii=False, indent=1)
# rilancio 15/12
