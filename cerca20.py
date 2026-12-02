import json
import cercocasa_social as cs
ids = cs.raccogli_id()
stat = {"ids": len(ids), "conteggi": {}, "errori": []}
tutti = []
for i in ids:
    try:
        a = cs.leggi_annuncio(i)
    except Exception as e:
        stat["errori"].append(f"{i}: {e}"); continue
    stat["conteggi"][str(i)] = len(a["foto"])
    tutti.append(a)
tutti.sort(key=lambda a: -len(a["foto"]))
json.dump({"stat": stat, "annunci": tutti[:60]}, open("annunci20.json", "w"), ensure_ascii=False, indent=1)
