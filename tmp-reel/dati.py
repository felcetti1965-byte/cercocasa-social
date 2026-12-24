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
    for q in ['adriatico', 'italian narrator', 'italian male']:
        r = requests.get('https://api.elevenlabs.io/v1/shared-voices', params={'search': q, 'page_size': 20}, headers=h, timeout=60)
        print('condivise', q, r.status_code)
        if r.ok:
            for v in r.json().get('voices', []):
                print('  ', v['voice_id'], v.get('public_owner_id'), v['name'], v.get('gender'), v.get('language'), v.get('free_users_allowed'))
    r = requests.get('https://api.elevenlabs.io/v1/user/subscription', headers=h, timeout=60)
    print('abbonamento', r.status_code, r.text[:400])
    r = requests.get('https://api.elevenlabs.io/v1/models', headers=h, timeout=60)
    if r.ok: print('modelli', [m['model_id'] for m in r.json()])
import cercocasa_social as c
aste = [5350, 5176, 5573, 6336, 5225, 5224, 5295, 5566, 4686, 5205, 5156, 6362]
ven = [6520, 6521, 6639, 6626, 6641, 6668, 6411, 6432, 6443, 6606]
out = {}
for i in aste + ven:
    try:
        r = c.HTTP.get(f'{c.SITO}/immobile.php?id={i}', timeout=60)
        if r.status_code == 404:
            print('non piu online', i); continue
        a = c.leggi_annuncio(i)
        t = re.sub(r"<(style|script|noscript)[^>]*>.*?</\1>", " ", r.text, flags=re.S | re.I)
        a['testo_pagina'] = c.pulisci(t)[:5000]
        out[i] = a
        for n, f in enumerate(a['foto'][:4]):
            ext = f.rsplit('.', 1)[-1].split('?')[0]
            open(f'tmp-reel/foto/{i}-{n}.{ext}', 'wb').write(c.HTTP.get(f, timeout=60).content)
        print('ok', i, a['titolo'], a['prezzo'], a['mq'], a['locali'], a['agenzia'], len(a['foto']), flush=True)
    except Exception as e:
        print('errore', i, e, flush=True)
json.dump(out, open('tmp-reel/dati.json', 'w'), ensure_ascii=False, indent=1)
