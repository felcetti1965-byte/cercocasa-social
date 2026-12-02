"""Crea le slide 1080x1350 dei caroselli immobili."""
import sys, glob, os
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
sys.path.insert(0, '/home/claude/avatar')
from caroselli import CAROSELLI

FOTO = Path('/home/claude/avatar/foto-car')
OUT = Path('/home/claude/avatar/caroselli-out')
G = '/home/claude/cercocasa-social/grafica/fonts'
LOGO = '/home/claude/avatar/logo-trasp.png'
FONT = f"""@font-face{{font-family:O;src:url(file://{G}/oswald-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:M;src:url(file://{G}/montserrat-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:M;src:url(file://{G}/montserrat-latin-500-normal.woff2);font-weight:500}}
html,body{{margin:0;width:1080px;height:1350px;overflow:hidden;background:#1F1F1F}}"""

COPERTINA = """<!doctype html><html><head><meta charset=utf-8><style>{font}
.f{{position:absolute;inset:0;background:url('file://{foto}') center/cover}}
.g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 45%,rgba(15,15,15,.92) 78%)}}
.logo{{position:absolute;left:44px;top:40px;width:150px}}
.chip{{position:absolute;right:44px;top:62px;background:#DB9C12;color:#1F1F1F;font:700 30px M;padding:14px 26px;border-radius:40px;letter-spacing:2px}}
.b{{position:absolute;left:60px;right:60px;bottom:70px}}
.l{{font:500 34px M;color:#F4F2ED;opacity:.9}}
.t{{font:700 76px/1.05 O;color:#fff;text-transform:uppercase;margin-top:14px}}
.p{{display:inline-block;font:700 92px O;color:#DB9C12;margin-top:22px}}
.s{{font:500 30px M;color:#F4F2ED;margin-top:18px;opacity:.85}}
</style></head><body><div class=f></div><div class=g></div><img class=logo src="file://{logo}">
<div class=chip>{tipo}</div><div class=b><div class=l>📍 {luogo}</div><div class=t>{titolo}</div>
<div class=p>{prezzo}</div><div class=s>Scorri per vedere la casa →</div></div></body></html>"""

FOTOSLIDE = """<!doctype html><html><head><meta charset=utf-8><style>{font}
.f{{position:absolute;inset:0;background:url('file://{foto}') center/cover}}
.logo{{position:absolute;right:34px;bottom:34px;width:120px;filter:drop-shadow(0 4px 10px rgba(0,0,0,.4))}}
.n{{position:absolute;left:34px;bottom:44px;background:rgba(20,20,20,.75);color:#F4F2ED;font:700 26px M;padding:10px 20px;border-radius:30px}}
</style></head><body><div class=f></div><img class=logo src="file://{logo}"><div class=n>{n}</div></body></html>"""

FINALE = """<!doctype html><html><head><meta charset=utf-8><style>{font}
body{{background:radial-gradient(circle at 50% 25%,#2c2c2c,#141414)}}
.w{{position:absolute;inset:0;padding:80px 80px;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;text-align:center}}
.logo{{width:250px}}
.t{{font:700 58px/1.1 O;color:#fff;text-transform:uppercase;margin-top:40px}}
.l{{font:500 32px M;color:#bdb8ae;margin-top:14px}}
ul{{list-style:none;padding:0;margin:44px 0 0;text-align:left}}
li{{font:500 36px M;color:#F4F2ED;margin:16px 0}} li b{{color:#DB9C12;margin-right:14px}}
.p{{font:700 84px O;color:#DB9C12;margin-top:36px}}
.u{{font:500 30px M;color:#F4F2ED;margin-top:auto}} .u b{{display:block;font:700 46px M;color:#DB9C12;margin-top:10px}}
.c{{font:500 26px M;color:#9a958c;margin-top:14px}}
</style></head><body><div class=w><img class=logo src="file://{logo}"><div class=t>{titolo}</div><div class=l>📍 {luogo}</div>
<ul>{dati}</ul><div class=p>{prezzo}</div>
<div class=u>Tutte le foto e i contatti<b>www.cercocasaumbria.it</b></div><div class=c>Codice annuncio {id}</div></div></body></html>"""


def render(pg, html, out):
    p = OUT / 'tmp.html'; p.write_text(html)
    pg.goto(f'file://{p}'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(350)
    pg.screenshot(path=str(out).replace('.jpg', '.png'))
    Image.open(str(out).replace('.jpg', '.png')).convert('RGB').save(out, quality=90)
    os.remove(str(out).replace('.jpg', '.png'))


OUT.mkdir(exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_page(viewport={'width': 1080, 'height': 1350})
    for c in CAROSELLI:
        foto = sorted(glob.glob(str(FOTO / f"{c['id']}-*")))
        # converte in jpg leggibili
        conv = []; visti = []
        def impronta(im):
            g = im.convert('L').resize((16, 16)); px = list(g.getdata()); m = sum(px) / len(px)
            return [p > m for p in px]
        for f in foto:
            try:
                im = Image.open(f).convert('RGB')
                if im.width < 600: continue
                h = impronta(im)
                if any(sum(a != b for a, b in zip(h, v)) < 20 for v in visti): continue
                visti.append(h)
                j = OUT / (Path(f).stem + '.src.jpg'); im.save(j, quality=92); conv.append(j)
            except Exception:
                pass
        conv = [x for k, x in enumerate(conv) if k not in c.get('escludi', [])]
        d = OUT / str(c['id']); d.mkdir(exist_ok=True)
        for x in d.glob('*.jpg'): x.unlink()
        render(pg, COPERTINA.format(font=FONT, foto=conv[0], logo=LOGO, **{k: c[k] for k in ('tipo', 'luogo', 'titolo', 'prezzo')}), d / '01.jpg')
        scelte = conv[1:9]
        for i, f in enumerate(scelte):
            render(pg, FOTOSLIDE.format(font=FONT, foto=f, logo=LOGO, n=f"{i + 2}/{len(scelte) + 2}"), d / f'{i + 2:02d}.jpg')
        dati = ''.join(f'<li><b>✓</b>{x}</li>' for x in c['dati'])
        render(pg, FINALE.format(font=FONT, logo=LOGO, dati=dati, id=c['id'], **{k: c[k] for k in ('luogo', 'titolo', 'prezzo')}), d / f'{len(scelte) + 2:02d}.jpg')
        print(c['id'], len(conv), 'foto usabili ->', len(list(d.glob('*.jpg'))), 'slide')
    br.close()
