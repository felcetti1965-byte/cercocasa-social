import json, sys, os, re
sys.path.insert(0, '.')
import requests
k = os.environ.get('ELEVENLABS_KEY', '')
print('chiave presente:', bool(k), flush=True)
if k:
    h = {'xi-api-key': k}
    r = requests.get('https://api.elevenlabs.io/v1/voices', headers=h, timeout=60)
    print('voci', r.status_code, r.text[:300] if not r.ok else '')
    if r.ok:
        for v in r.json().get('voices', []):
            print('  ', v['voice_id'], v['name'], v.get('category'), v.get('labels'))
    r = requests.get('https://api.elevenlabs.io/v1/shared-voices?search=italian%20narrator&page_size=30&language=it', headers=h, timeout=60)
    print('condivise', r.status_code)
    if r.ok:
        for v in r.json().get('voices', []):
            print('  ', v['voice_id'], v.get('public_owner_id'), v['name'], v.get('gender'), v.get('free_users_allowed'))
    r = requests.get('https://api.elevenlabs.io/v1/user/subscription', headers=h, timeout=60)
    print('abbonamento', r.status_code, r.text[:400])
import cercocasa_social as c
aste = [5576, 5573, 5617, 5156, 5401, 6368, 5176, 6243, 5185, 6306]
aff = [5587, 6308, 6266, 6264, 6265, 6407, 6372, 6396, 6395, 6441, 6430, 6431, 6427, 6428, 6429, 6446, 6609, 6588, 6439, 5683, 5678, 5726]
out = {}
for i in aste + aff:
    try:
        r = c.HTTP.get(f'{c.SITO}/immobile.php?id={i}', timeout=60)
        if r.status_code == 404:
            print('non piu online', i); continue
        a = c.leggi_annuncio(i)
        t = re.sub(r"<(style|script|noscript)[^>]*>.*?</\1>", " ", r.text, flags=re.S | re.I)
        a['testo_pagina'] = c.pulisci(t)[:5000]
        out[i] = a
        for n, f in enumerate(a['foto'][:4 if i in aste else 5]):
            ext = f.rsplit('.', 1)[-1].split('?')[0]
            open(f'tmp-reel/foto/{i}-{n}.{ext}', 'wb').write(c.HTTP.get(f, timeout=60).content)
        print('ok', i, a['titolo'], a['prezzo'], a['mq'], a['locali'], len(a['foto']), flush=True)
    except Exception as e:
        print('errore', i, e, flush=True)
json.dump(out, open('tmp-reel/dati.json', 'w'), ensure_ascii=False, indent=1)
