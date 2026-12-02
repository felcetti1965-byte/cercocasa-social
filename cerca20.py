import json, sys
import cercocasa_social as cs
ids = cs.raccogli_id()
cs.log("annunci trovati", len(ids))
ok = []
for i in ids:
    try:
        a = cs.leggi_annuncio(i)
    except Exception as e:
        cs.log("saltato", i, e); continue
    if len(a["foto"]) >= 20:
        ok.append(a); cs.log("OK", i, len(a["foto"]), a["titolo"][:60])
json.dump(ok, open("annunci20.json", "w"), ensure_ascii=False, indent=1)
cs.log("con almeno 20 foto:", len(ok))
