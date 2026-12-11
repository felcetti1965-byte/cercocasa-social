"""Reel 'Alvaro presenta l'annuncio' – stile presentatore (dal 11/12/2026, approvato da Alvaro).
Alvaro scontornato davanti a una parete chiara, alternato alle foto della casa a tutto schermo,
segnaposto con la zona all'inizio, schede grandi (metri, prezzo, sito), sottotitoli puliti, chiusura Cercocasa.

Parte dal video HeyGen gia' montato (annuncio-ID.mp4: voce + Alvaro) e dalle foto in caroselli/ID/.
La frase del sito viene sempre presa dal reel 5564, dove "cercocasaumbria" ha l'accento giusto (Ùmbria);
dagli altri video si tiene solo "codice NNNN".

Uso:  python3 reel_presentatore.py ID [uscita.mp4] [--prova t1 t2 ...]
Serve il modello di scontorno RVM (rvm_mobilenetv3_fp32.onnx, variabile RVM_MODEL):
https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx
Le righe di ogni annuncio (inizio e fine di ogni frase nel video originale) sono in CONFIG qui sotto:
per un annuncio nuovo si ricavano con un riconoscimento vocale o a orecchio.
"""
import cv2, numpy as np, subprocess, math, sys, os, re, glob
import onnxruntime as ort
from PIL import Image, ImageDraw, ImageFont, ImageFilter

QUI = os.path.dirname(os.path.abspath(__file__)) + '/'
G = QUI + '../grafica/'
W, H, FPS = 1080, 1920, 30
ORO = (219, 156, 18); GIALLO = (255, 196, 61)
FP = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
SITO = ('annuncio-5564-v1.mp4', 49.50, 52.95)          # "Foto e contatti su cercocasaumbria.it" detto bene

# righe: (inizio, fine) di ogni frase da tenere, nel video originale; testo = sottotitolo (*parola* = in giallo)
CONFIG = {
 '4128': dict(citta='MASSA MARTANA', sotto='Perugia · Umbria', luogo='Massa Martana (PG)', prezzo='€ 435.000',
   parete=(232, 224, 208), zoom=[1.85, 1.6], spost=0, musica='atlasaudio-corporate-corporate-music-507826.mp3',
   righe=[(1.114, 8.994, 'Un *casale in pietra* con oltre *5 ettari* di terreno e gli *ulivi*'),
          (9.525, 15.828, 'Posizione *panoramica* e riservata, ma facile da raggiungere'),
          (16.514, 19.333, 'Il casale è diviso in *2 abitazioni* indipendenti'),
          (19.909, 27.2, 'Al piano terra un appartamento di circa *107 m²* con la sua cucina'),
          (27.719, 37.565, 'Sopra la casa principale, di circa *160 m²*, con il salone e il camino'),
          (38.185, 42.487, 'Poi la cucina, un soggiorno, *3 camere* e *2 bagni*'),
          (52.592, 56.097, 'Il prezzo è di *435.000 euro*')],
   schede=[(2, '2 case', 'indipendenti'), (6, '€ 435.000', 'Massa Martana (PG)')],
   codice=(59.599, 61.829, '4128')),
 '4206': dict(citta='MAGIONE', sotto='Lago Trasimeno', luogo='Magione (PG)', prezzo='€ 93.000',
   parete=(205, 212, 218), zoom=[1.55, 1.8], spost=-70, musica='folk_tales-corporate-time-566525.mp3',
   righe=[(1.098, 6.31, 'Svegliarti con la vista sul *Lago Trasimeno?* Guarda questo appartamento'),
          (6.777, 11.631, 'Un borgo di *Magione* affacciato sul lago, in un edificio antico in pietra'),
          (12.274, 19.835, 'Secondo piano, circa *89 m²*, ristrutturato con cura nel *2007*'),
          (20.567, 26.908, 'Soggiorno con angolo cottura e *vista lago*, camera matrimoniale e bagno'),
          (27.399, 34.467, 'Una seconda camera con *ingresso indipendente*, per ospiti o come studio'),
          (44.32, 47.353, 'Fuori un giardino comune di circa *200 m²*'),
          (47.859, 50.03, 'Il prezzo è di *93.000 euro*')],
   schede=[(2, '89 m²', 'secondo piano'), (6, '€ 93.000', 'Magione (PG)')],
   codice=(53.89, 55.803, '4206')),
 '5486': dict(citta='ASSISI', sotto='Centro storico', luogo='Assisi (PG)', prezzo='€ 450.000',
   parete=(208, 212, 200), zoom=[1.7, 1.9], spost=70, musica='the_mountain-corporate-522454.mp3',
   righe=[(1.115, 7.082, 'Un *giardino privato* nel centro storico di *Assisi*: non capita spesso'),
          (7.562, 13.247, 'Secondo piano di un piccolo palazzo di *8 appartamenti*, in una via tranquilla'),
          (13.856, 19.846, 'Il punto forte è il giardino di circa *350 m²*, con vista sulla vallata'),
          (20.476, 24.851, 'Entri dall\'atrio del palazzo o *direttamente dal giardino*'),
          (25.402, 31.703, 'Dentro un soggiorno luminoso con una *grande vetrata* sul giardino'),
          (32.323, 39.091, 'Zona notte con *2 camere matrimoniali* e il bagno'),
          (39.547, 42.36, 'Il prezzo è di *450.000 euro*')],
   schede=[(2, '350 m²', 'di giardino privato'), (6, '€ 450.000', 'Assisi (PG)')],
   codice=(46.077, 48.721, '5486')),
 '5564': dict(citta='CORCIANO', sotto='San Mariano · Perugia', luogo='San Mariano di Corciano (PG)', prezzo='€ 440.000',
   parete=(236, 232, 224), zoom=[1.15, 1.0], spost=0, musica='jonasblakewood-ambient-corporate-ambient-corporate-music-593999.mp3',
   # video rifatto l'11/12 col cappotto cammello e le piantine (vecchio: annuncio-5564-v1.mp4)
   righe=[(0.31, 5.47, 'Un *attico* a *San Mariano di Corciano*, appena ristrutturato'),
          (6.07, 11.25, '*131 m²* su due livelli, materiali di qualità e design moderno'),
          (11.68, 18.15, 'Soggiorno a *doppia altezza*, *terrazzo* abitabile e balcone tutto intorno'),
          (18.65, 24.32, 'Esposto a est e sud: *luce tutto il giorno* e vista sulla collina'),
          (24.75, 32.26, 'Pranzo, cucina, matrimoniale con *cabina armadio* e bagno, secondo bagno'),
          (32.76, 39.23, 'Sopra: *studio* con terrazzo a tasca, seconda camera e *terzo bagno*'),
          (39.69, 43.77, 'In parte arredato. Il prezzo è di *440.000 euro*')],
   salta=('04',),                      # 04 = planimetria
   schede=[(1, '131 m²', 'su due livelli'), (6, '€ 440.000', 'San Mariano di Corciano')],
   cima=.02, sito=(44.34, 47.41), codice=(47.77, 50.86, '5564')),
 '4088': dict(citta='BASTIA UMBRA', sotto='vista su Assisi', luogo='Bastia Umbra (PG)', prezzo='€ 640.000',
   parete=(226, 220, 210), zoom=[1.15, 1.0], spost=0, musica='alex-morgan-corporate-marimba-business-background-563569.mp3',
   # video rifatto l'11/12 con l'abito grigio e la cartellina (vecchio: annuncio-4088-v1.mp4)
   righe=[(0.31, 7.04, 'Oggi ti porto a *Bastia Umbra*, a vedere un *casale in pietra*'),
          (7.58, 15.75, 'Ristrutturato con i materiali originali: *pietra a vista*, cotto, parquet e travi'),
          (16.26, 19.67, 'Circa *400 m²* su due livelli'),
          (20.14, 24.66, 'Piano terra: monolocale, *salone rustico* con camino e studio'),
          (25.17, 31.71, 'Primo piano: *3 camere*, ognuna col suo bagno, e un *secondo appartamento*'),
          (32.28, 39.84, '*4 ingressi* separati: oggi è affittato a *uso turistico*'),
          (40.41, 46.90, 'Porticato e giardino di circa *6.000 m²*, con pozzo e *vista su Assisi*'),
          (47.10, 49.64, 'Il prezzo è di *640.000 euro*')],
   schede=[(2, '400 m²', 'su due livelli'), (7, '€ 640.000', 'Bastia Umbra (PG)')],
   cima=.02, sito=(50.10, 53.54), codice=(53.94, 55.77, '4088')),
 '6312': dict(citta='CITTÀ DI CASTELLO', sotto='Perugia · Umbria', luogo='Città di Castello (PG)', prezzo='€ 198.000',
   parete=(214, 200, 186), zoom=[1.9, 1.5], spost=0, musica='paoloargento-business-of-the-year-award-161460.mp3',
   righe=[(1.115, 7.092, 'Un pezzo di *Umbria* autentica: *casale in pietra* sulle colline'),
          (7.617, 15.183, 'Tre livelli, circa *300 m²*, posizione tranquilla e *panoramica*'),
          (15.793, 22.645, 'Pietra a vista, cornicione in laterizio, scuri in legno'),
          (23.157, 26.494, 'È *abitabile*, con spazi grandi da ripensare'),
          (27.122, 33.64, 'Intorno un terreno di circa *45.000 m²*: giardino, orto e parcheggio'),
          (34.195, 40.898, 'Casa principale, seconda casa o *agriturismo*'),
          (41.416, 43.823, 'Il prezzo è di *198.000 euro*')],
   schede=[(1, '300 m²', 'su tre livelli'), (4, '45.000 m²', 'di terreno'), (6, '€ 198.000', 'Città di Castello (PG)')],
   codice=(47.981, 50.233, '6312')),
}


def font(s, n='SemiBold'):
    f = ImageFont.truetype(FP, s); f.set_variation_by_name(n); return f


def canvas():
    im = Image.new('RGBA', (W, H)); return im, ImageDraw.Draw(im)


def over(fr, ov, a=1, dy=0):
    if a <= 0: return
    if dy: ov = np.roll(ov, int(dy), 0)
    al = ov[..., 3]; r = np.flatnonzero(al.any(1)); c = np.flatnonzero(al.any(0))
    if not len(r): return
    y0, y1, x0, x1 = r[0], r[-1] + 1, c[0], c[-1] + 1
    o = ov[y0:y1, x0:x1].astype('f4'); m = o[..., 3:] / 255 * a
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - m) + o[..., :3] * m).astype('u1')


def sottotitolo(s, y=1400):
    f = font(56); parts = []; on = False
    for k in s.split('*'):
        for w in k.split(): parts.append((w, on))
        on = not on
    unite = []
    for w, o in parts:                      # la punteggiatura resta attaccata alla parola prima
        if unite and re.fullmatch(r'[.,:;?!]+', w): unite[-1] = (unite[-1][0] + w, unite[-1][1])
        else: unite.append((w, o))
    parts = unite
    sp = f.getlength(' '); lw = lambda r: sum(f.getlength(w) + sp for w, _ in r) - sp
    rows = [parts] if lw(parts) <= 860 else min(([parts[:i], parts[i:]] for i in range(1, len(parts))), key=lambda q: max(map(lw, q)))
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); y0 = y - 35 * len(rows)
    for dark in (1, 0):
        yy = y0
        for r in rows:
            x = (W - lw(r)) / 2
            for w, o in r:
                d.text((x, yy), w, font=f, fill=(0, 0, 0, 255) if dark else ((*GIALLO, 255) if o else (255, 255, 255, 255)),
                       stroke_width=5 if dark else 0, stroke_fill=(0, 0, 0, 235)); x += f.getlength(w) + sp
            yy += 72
        if dark: im = im.filter(ImageFilter.GaussianBlur(5)); im = Image.alpha_composite(im, im); d = ImageDraw.Draw(im)
    return np.array(im)


DEBOLI = set('di a da in con su per tra fra e o il lo la i gli le un uno una del della dei dal dalla nel nella sul sulla al alla che con'.split())


def spezza(testo, lim=40):
    """divide la frase in pezzi da 1-2 righe, meglio dopo la punteggiatura"""
    w = testo.split(); out = []; cur = []
    for p in w:
        cur.append(p); s = ' '.join(cur).replace('*', '')
        corta = re.sub(r'[^a-zàèéìòù]', '', p.lower()) in DEBOLI or re.fullmatch(r'\*?[\d.,]+', p) is not None
        if (len(s) >= lim and not corta) or len(s) >= lim + 14 or (re.search(r'[.,:?!]\*?$', p) and len(s) >= 18):
            out.append(cur); cur = []
    if cur:
        if out and len(' '.join(cur)) < 12: out[-1] += cur
        else: out.append(cur)
    # le parole in giallo non devono restare aperte tra un pezzo e l'altro
    res = []; aperto = False
    for c in out:
        t = ' '.join(c)
        if aperto: t = '*' + t
        aperto = t.count('*') % 2 == 1
        if aperto: t += '*'
        res.append(t)
    return res


def scheda(big, small, y=1230):
    im, d = canvas(); f = font(96 if len(big) < 14 else 74, 'ExtraBold'); g = font(40, 'SemiBold')
    w = max(f.getlength(big), g.getlength(small)) + 90
    d.rounded_rectangle((540 - w / 2, y - 104, 540 + w / 2, y + 84), 26, fill=(31, 31, 31, 235))
    d.text((540, y - 32), big, font=f, fill=GIALLO, anchor='mm'); d.text((540, y + 46), small, font=g, fill='white', anchor='mm')
    return np.array(im)


def segnaposto(citta, sotto):
    P, d = canvas(); cx, cy = 540, 760
    d.ellipse((cx - 88, cy - 88, cx + 88, cy + 88), fill=ORO + (255,)); d.polygon([(cx - 80, cy + 38), (cx + 80, cy + 38), (cx, cy + 190)], fill=ORO + (255,))
    d.ellipse((cx - 36, cy - 36, cx + 36, cy + 36), fill=(255, 255, 255, 255))
    sh = Image.new('RGBA', (W, H)); sh.putalpha(P.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .5)))
    P = np.array(Image.alpha_composite(sh, P))
    Q, d = canvas(); f = font(74 if len(citta) < 14 else 62, 'ExtraBold'); w = f.getlength(citta)
    d.rounded_rectangle((540 - w / 2 - 40, 440, 540 + w / 2 + 40, 556), 20, fill=(31, 31, 31, 240)); d.text((540, 498), citta, font=f, fill='white', anchor='mm')
    f = font(42, 'Bold'); w = f.getlength(sotto)
    d.rounded_rectangle((540 - w / 2 - 28, 572, 540 + w / 2 + 28, 640), 16, fill=ORO + (255,)); d.text((540, 606), sotto, font=f, fill=(31, 31, 31), anchor='mm')
    return P, np.array(Q)


def parete(colore, seme):
    rng = np.random.default_rng(seme); m = np.zeros((H, W), 'f4')
    for s, a in ((6, 9), (20, 6), (90, 3), (400, 1.6)):
        m += cv2.resize(rng.normal(0, 1, (int(s * 1.78) + 2, s)).astype('f4'), (W, H), interpolation=cv2.INTER_CUBIC) * a * .55
    yy, xx = np.mgrid[0:H, 0:W]; lit = 1.03 - .20 * np.hypot((xx - 420) / 1100, (yy - 700) / 1500) ** 1.6
    return np.clip((np.array(colore, 'f4')[None, None] + m[..., None]) * lit[..., None], 0, 255)


def foto_annuncio(id, salta=()):
    """foto vere del carosello: senza copertina, senza scheda finale, senza planimetrie"""
    fs = sorted(glob.glob(QUI + f'caroselli/{id}/*.jpg'))[1:-1]; ok = []
    for f in fs:
        i = cv2.imread(f); hsv = cv2.cvtColor(i, cv2.COLOR_BGR2HSV)
        if i.mean() > 205 and hsv[..., 1].mean() < 25: continue        # planimetria
        if os.path.basename(f)[:2] in salta: continue
        ok.append(f)
    return ok


class Ritaglio:
    """Alvaro scontornato dal video originale (RVM)"""
    def __init__(s, video, X0, Y0, S):
        s.v, s.X0, s.Y0, s.S = video, X0, Y0, S

    def apri(s, t0):
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0:.4f}', '-i', s.v, '-vf', f'crop={W - s.X0}:{H - s.Y0}:{s.X0}:{s.Y0}',
                                '-r', '30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        s.r = [np.zeros((1, 1, 1, 1), 'f4')] * 4; s.primo = True; return s

    def chiudi(s): s.p.kill()

    def prossimo(s):
        b = s.p.stdout.read((W - s.X0) * (H - s.Y0) * 3)
        c = np.frombuffer(b, 'u1').reshape(H - s.Y0, W - s.X0, 3)
        x = (c.astype('f4') / 255).transpose(2, 0, 1)[None]
        for _ in range(4 if s.primo else 1):
            fg, pha, *s.r = s.S.run(None, {'src': x, 'r1i': s.r[0], 'r2i': s.r[1], 'r3i': s.r[2], 'r4i': s.r[3], 'downsample_ratio': np.array([.5], 'f4')})
        s.primo = False
        return fg[0].transpose(1, 2, 0) * 255, np.clip((pha[0, 0] - .28) / .70, 0, 1)


def trova_persona(video, S, tempi, cima=.35):
    """dove sta Alvaro nel video originale: centro della testa, cima della testa, bordo sinistro"""
    xs, tops, cxs = [], [], []
    for t in tempi:
        f = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', video, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        x = (np.frombuffer(f, 'u1').reshape(H, W, 3).astype('f4') / 255).transpose(2, 0, 1)[None]; r = [np.zeros((1, 1, 1, 1), 'f4')] * 4
        for _ in range(6):
            fg, pha, *r = S.run(None, {'src': x, 'r1i': r[0], 'r2i': r[1], 'r3i': r[2], 'r4i': r[3], 'downsample_ratio': np.array([.25], 'f4')})
        a = pha[0, 0] > .5; a[:int(H * cima)] = False                  # sopra ci sono logo, prezzo e scritte
        rows = np.flatnonzero(a.sum(1) > 25); top = rows[0]
        head = a[top:top + 160]; cxs.append(np.flatnonzero(head.any(0)).mean())
        tops.append(top); xs.append(np.flatnonzero(a.any(0))[0])
    return float(np.median(cxs)), float(np.median(tops)), int(min(xs))


def costruisci(id, uscita, prova=None):
    C = CONFIG[id]; video = QUI + f'annuncio-{id}.mp4'
    so = ort.SessionOptions(); so.intra_op_num_threads = 2
    S = ort.InferenceSession(os.environ.get('RVM_MODEL', 'rvm_mobilenetv3_fp32.onnx'), so, providers=['CPUExecutionProvider'])
    vdur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', video]))
    CX, TOP, XL = trova_persona(video, S, [4, vdur * .4, vdur * .75], C.get('cima', .35))
    X0 = max(0, XL - 60) // 2 * 2; Y0 = int(max(0, TOP - 70)) // 2 * 2; rit = Ritaglio(video, X0, Y0, S)
    muro = parete(C['parete'], int(id)); foto = foto_annuncio(id, C.get('salta', ()))
    logo = Image.open(G + 'logo-cercocasa-tondo.png').convert('RGBA'); logo = logo.crop(logo.getbbox()); logo.thumbnail((170, 170))
    L, _ = canvas(); L.paste(logo, (54, 200), logo); L = np.array(L)
    PIN, TIT = segnaposto(C['citta'], C['sotto'])

    # pezzi audio/video: frasi del video originale, poi la frase del sito (dal 5564) e il codice
    righe = C['righe']; pezzi = []
    for k, (s, e, txt) in enumerate(righe):
        pezzi.append(dict(src=video, a=s - .10, b=e + .16, riga=k, testo=txt))
    if C.get('sito'):                       # video nuovi: la frase del sito e' gia' detta bene nello stesso video
        pezzi.append(dict(src=video, a=C['sito'][0] - .05, b=C['sito'][1] + .10, riga='sito', testo=None))
    else:
        pezzi.append(dict(src=QUI + SITO[0], a=SITO[1], b=SITO[2] + .05, riga='sito', testo=None))
    if C['codice']:
        pezzi.append(dict(src=video, a=C['codice'][0], b=C['codice'][1] + .16, riga='codice', testo=None))
    else:                                     # 5564: "con il codice ..." segue direttamente
        pezzi.append(dict(src=video, a=SITO[2] + .05, b=56.70, riga='codice', testo=None))
    codice = C['codice'][2] if C['codice'] else id

    # scene: ogni frase lunga si divide in due; si alternano Alvaro (A) e foto (P)
    scene = []; ia = 0; pf = 0; schema = ['A', 'P', 'P']; n = 0
    for pz in pezzi:
        a, b = pz['a'], pz['b']; parti = [(a, b)]
        if b - a > 4.6: m = a + (b - a) * .5; parti = [(a, m), (m, b)]
        for x, y in parti:
            if not scene: tipo = 'PIN'
            else:
                tipo = schema[n % 3]; n += 1
                if pz['riga'] in ('sito', 'codice') or y > vdur - .15: tipo = 'P'
            if tipo == 'A':
                z = C['zoom'][ia % len(C['zoom'])]; ia += 1; scene.append(dict(pz=pz, a=x, b=y, tipo='A', z=z))
            else:
                scene.append(dict(pz=pz, a=x, b=y, tipo='P', foto=foto[pf % len(foto)], dir=1 if pf % 2 == 0 else -1)); pf += 1

    # sottotitoli in tempo del pezzo di origine
    SUB = []
    for pz in pezzi:
        if pz['riga'] == 'sito':
            m = pz['a'] + 1.0; SUB += [(pz, pz['a'] + .07, m, sottotitolo('Foto e contatti')), (pz, m, pz['b'], sottotitolo('su *cercocasaumbria.it*'))]
        elif pz['riga'] == 'codice':
            SUB.append((pz, pz['a'], pz['b'] + 9, sottotitolo(f'codice *{codice}*')))
        else:
            ch = spezza(pz['testo']); tot = sum(len(c) + 6 for c in ch); t = pz['a'] + .1; disp = pz['b'] - pz['a'] - .2
            for c in ch:
                d = disp * (len(c) + 6) / tot; SUB.append((pz, t, t + d, sottotitolo(c))); t += d
    SCH = {}
    for k, big, small in C['schede']: SCH[k] = scheda(big, small)
    SCH['sito'] = scheda('cercocasaumbria.it', f'codice annuncio {codice}')
    CODSUB = sottotitolo(f'con il codice *{codice}*')

    FO = {}
    def fotogramma_foto(f, p, dr):
        if f not in FO:
            i = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB)[:1205]
            i = cv2.resize(i, None, fx=1.7, fy=1.7, interpolation=cv2.INTER_LANCZOS4); FO[f] = cv2.addWeighted(i, 1.35, cv2.GaussianBlur(i, (0, 0), 2), -.35, 0)
        i = FO[f]; h, w = i.shape[:2]; z = H / h * (1 + .05 * p); e = p * p * (3 - 2 * p) * .5 + p * .5; k = e if dr > 0 else 1 - e
        M = np.array([[z, 0, -(w * z - W) * (.12 + .76 * k)], [0, z, -(h * z - H) / 2]], 'f4')
        return cv2.warpAffine(i, M, (W, H), flags=cv2.INTER_LINEAR)

    def fotogramma_alvaro(fg, a, z, p):
        z = z * (1 + .025 * p); hy = max(360 if z < 1.75 else 330, H - (H - TOP) * z)
        ox = 540 + C['spost'] - (CX - X0) * z; oy = hy - (TOP - Y0) * z
        M = np.array([[z, 0, ox], [0, z, oy]], 'f4')
        A = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC).clip(0, 1)
        F = cv2.warpAffine(fg, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        F = F + .45 * (F - cv2.GaussianBlur(F, (0, 0), 1.6))
        sh = cv2.resize(cv2.GaussianBlur(cv2.resize(A, (W // 8, H // 8)), (0, 0), 7), (W, H))
        sh = cv2.warpAffine(sh, np.float32([[1, 0, 36], [0, 1, 26]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
        b = muro * (1 - .30 * sh[..., None]); F = F * np.array([1.0, .99, .965])
        return (b * (1 - A[..., None]) + F * A[..., None]).clip(0, 255).astype('u1')

    def veste(fr, pz, t, primo):
        if primo:
            u = t - pz['a']; k = min(1, max(0, (u - .15) / .4)); bb = 1 - (1 - k) ** 3
            over(fr, PIN, min(1, k * 3), -260 * (1 - bb) + (12 * math.sin(u * 5) if k >= 1 else 0)); over(fr, TIT, min(1, max(0, u / .25)))
        over(fr, L)
        k = pz['riga']
        if k in SCH and k != 'sito':
            t0 = pz['a'] + (pz['b'] - pz['a']) * .3
            if t >= t0: q = min(1, (t - t0) / .25); over(fr, SCH[k], q, 40 * (1 - q) ** 2)
        if k in ('sito', 'codice'):
            t0 = pz['a'] + (1.0 if k == 'sito' else 0)
            if t >= t0: q = min(1, (t - t0) / .25) if k == 'sito' else 1; over(fr, SCH['sito'], q, 40 * (1 - q) ** 2)
        for p2, a, b, o in SUB:
            if p2 is pz and a <= t < b: over(fr, o, min(1, (t - a) / .1)); break
        return fr

    def disegna(sc, i, n, rr):
        t = sc['a'] + i / FPS; p = i / max(1, n)
        if sc['tipo'] == 'A':
            fg, a = rr.prossimo(); fr = fotogramma_alvaro(fg, a, sc['z'], p)
        else:
            fr = fotogramma_foto(sc['foto'], p, sc['dir'])
        return veste(fr, sc['pz'], t, sc is scene[0])

    if prova:                                       # fotogrammi di prova ai tempi d'uscita indicati
        out = []; tt = 0; pos = []
        for sc in scene:
            n = round((sc['b'] - sc['a']) * FPS); pos.append((tt, tt + n / FPS, sc, n)); tt += n / FPS
        for T in prova:
            t0, t1, sc, n = next(x for x in pos if x[0] <= T < x[1]); i = int((T - t0) * FPS)
            rr = rit.apri(sc['a']) if sc['tipo'] == 'A' else None
            if rr:
                for _ in range(i): rr.prossimo()
            fr = disegna(sc, i, n, rr); rr and rr.chiudi()
            out.append(cv2.resize(fr, (360, 640), interpolation=cv2.INTER_AREA))
        Image.fromarray(np.hstack(out)).save(uscita); print('durata prevista', round(tt + 4, 1)); return

    muto = uscita + '.muto.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', muto], stdin=subprocess.PIPE)
    audio = []
    for sc in scene:
        n = round((sc['b'] - sc['a']) * FPS); rr = rit.apri(sc['a']) if sc['tipo'] == 'A' else None
        for i in range(n): ff.stdin.write(disegna(sc, i, n, rr).tobytes())
        rr and rr.chiudi(); audio.append((sc['pz']['src'], sc['a'], sc['a'] + n / FPS))
        print(round(sc['a'], 2), sc['tipo'], flush=True)
    fin = np.array(Image.open(G + 'chiusura-reel.png').convert('RGB').resize((W, H)))
    for i in range(120):
        fr = (fin * min(1, (i + 3) / 10)).astype('u1')
        if 3 <= i < 110: over(fr, CODSUB, min(1, (i - 3) / 4), 190)
        ff.stdin.write(fr.tobytes())
    ff.stdin.close(); ff.wait()
    D = sum(b - a for _, a, b in audio) + 4
    fonti = sorted(set(s for s, _, _ in audio)); idx = {s: k for k, s in enumerate(fonti)}
    # pezzi consecutivi della stessa fonte si uniscono (niente scatti nella voce)
    unite = []
    for s, a, b in audio:
        if unite and unite[-1][0] == s and abs(unite[-1][2] - a) < 1e-3: unite[-1][2] = b
        else: unite.append([s, a, b])
    fc = ''.join(f'[{idx[s]}:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,'
                 f'afade=in:d=0.015,afade=out:st={b - a - .015:.4f}:d=0.015[a{k}];' for k, (s, a, b) in enumerate(unite))
    m = len(fonti)
    fc += ''.join(f'[a{k}]' for k in range(len(unite))) + f'concat=n={len(unite)}:v=0:a=1,apad=pad_dur=4[v];' \
          f'[{m}:a]atrim=0:{D},volume=0.10,afade=in:d=0.5,afade=out:st={D - 2}:d=2,aresample=48000,aformat=channel_layouts=stereo[mu];' \
          f'[v][mu]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5,aresample=48000[o]'
    cmd = ['ffmpeg', '-v', 'error', '-y']
    for s in fonti: cmd += ['-i', s]
    cmd += ['-i', QUI + '../' + C['musica'], '-i', muto, '-filter_complex', fc, '-map', f'{m + 1}:v', '-map', '[o]',
            '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{D:.3f}', '-movflags', '+faststart', uscita]
    subprocess.run(cmd, check=True); os.remove(muto); print(uscita, round(D, 1))


if __name__ == '__main__':
    a = sys.argv[1:]; id = a[0]
    if '--prova' in a:
        costruisci(id, f'prova-{id}.png', [float(x) for x in a[a.index('--prova') + 1:]])
    else:
        costruisci(id, a[1] if len(a) > 1 else QUI + f'annuncio-{id}-presentatore.mp4')
