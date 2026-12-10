import json, sys, os, re, html
sys.path.insert(0, '.')
import requests
k = os.environ.get('ELEVENLABS_KEY', '')
print('chiave presente:', bool(k), flush=True)
if k:
    h = {'xi-api-key': k}
    r = requests.get('https://api.elevenlabs.io/v1/voices', headers=h, timeout=60)
    print('voci', r.status_code)
    if r.ok:
        for v in r.json().get('voices', []):
            print('  ', v['voice_id'], v['name'], v.get('category'), v.get('labels'))
    r = requests.get('https://api.elevenlabs.io/v1/shared-voices?search=italian%20narrator&page_size=20&language=it', headers=h, timeout=60)
    print('condivise', r.status_code)
    if r.ok:
        for v in r.json().get('voices', []):
            print('  ', v['voice_id'], v['name'], v.get('gender'), v.get('free_users_allowed'))
import cercocasa_social as c
aste = [6420, 6355, 6368, 6366, 5225, 5224, 5219, 6364]
vend = [6405, 5614, 6410, 6281, 6317, 5736, 5623]
out = {}
for i in aste + vend:
    try:
        r = c.HTTP.get(f'{c.SITO}/immobile.php?id={i}', timeout=60)
        if r.status_code == 404:
            print('non piu online', i); continue
        a = c.leggi_annuncio(i)
        t = re.sub(r"<(style|script|noscript)[^>]*>.*?</\1>", " ", r.text, flags=re.S | re.I)
        a['testo_pagina'] = c.pulisci(t)[:6000]
        out[i] = a
        for n, f in enumerate(a['foto'][:4 if i in aste else 8]):
            ext = f.rsplit('.', 1)[-1]
            open(f'tmp-reel/foto/{i}-{n}.{ext}', 'wb').write(c.HTTP.get(f, timeout=60).content)
        print('ok', i, a['titolo'], a['prezzo'], a['mq'], a['locali'], len(a['foto']), flush=True)
    except Exception as e:
        print('errore', i, e, flush=True)
json.dump(out, open('tmp-reel/dati.json', 'w'), ensure_ascii=False, indent=1)
