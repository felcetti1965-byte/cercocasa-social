"""Monta un reel 'Alvaro parla' da un video HeyGen su sfondo verde (look invernali, dicembre 2026).
Toglie il verde, mette Alvaro davanti a una parete chiara, aggiunge sottotitoli grandi (cifre e parole chiave
in giallo), logo e chiusura Cercocasa.
Uso: python3 monta_avatar.py heygen.mp4 testo.txt uscita.mp4 [colore_parete R,G,B]
testo.txt: il testo detto nel video (serve per i sottotitoli)."""
import sys, re, subprocess, numpy as np
from PIL import Image
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from reel_presentatore import parete, G

src, testo_f, out = sys.argv[1:4]
col = tuple(int(x) for x in sys.argv[4].split(',')) if len(sys.argv) > 4 else (226, 220, 210)
W, H = 1080, 1920
testo = open(testo_f).read().strip().replace('Ùmbria', 'Umbria')
CHIAVI = set('umbria perugia terni cercocasa alvaro caparra preliminare notaio confirmatoria penitenziale catastale '
             'visura anticipo banca mutuo asta aste perizia custode canone concordato cedolare uppi muffa rumori '
             'rata stipendio avvisi interessi penali registro'.split())

def chunks(t):
    out = []; cur = []
    for p in t.split():
        cur.append(p); s = ' '.join(cur)
        if len(s) >= 16 or (re.search(r'[.,:?!]$', p) and len(s) >= 8):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def fmt(ws):
    o = []
    for w in ws:
        base = re.sub(r'[^\wàèéìòù]', '', w.lower())
        if base in CHIAVI or re.search(r'\d', w): o.append(r'{\c&H3DC4FF&}' + w.upper() + r'{\c&HFFFFFF&}')
        else: o.append(w.upper())
    return ' '.join(o)

def ts(s): return f"0:{int(s // 60):02d}:{s % 60:05.2f}"

dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
# parlato: dal primo all'ultimo suono
e = subprocess.run(['ffmpeg', '-i', src, '-af', 'silencedetect=n=-35dB:d=0.25', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', e)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', e)]
t0 = en[0] if en and st and st[0] < 0.05 else 0.1
t1 = st[-1] if st and st[-1] > dur - 2 else dur - 0.1
ck = chunks(testo); tot = sum(len(' '.join(c)) + 5 for c in ck); t = t0
ass = ["[Script Info]", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV",
       "Style: S,Montserrat,88,&H00FFFFFF,&H00141414,&H64000000,1,1,8,4,2,60,60,520", "", "[Events]", "Format: Layer, Start, End, Style, Text"]
for c in ck:
    d = (t1 - t0) * (len(' '.join(c)) + 5) / tot
    ass.append(r"Dialogue: 0,%s,%s,S,{\fad(60,0)\t(0,120,\fscx104\fscy104)\t(120,200,\fscx100\fscy100)}%s" % (ts(t), ts(t + d), fmt(c))); t += d
open('/tmp/_sub.ass', 'w').write('\n'.join(ass) + '\n')

Image.fromarray(parete(col, 7).astype('u1')).save('/tmp/_parete.png')
logo = Image.open(G + 'logo-cercocasa-tondo.png').convert('RGBA'); logo = logo.crop(logo.getbbox()); logo.thumbnail((190, 190)); logo.save('/tmp/_logo.png')
# colore del verde dall'angolo del video
f = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '1', '-i', src, '-frames:v', '1', '-vf', 'crop=40:40:10:10', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
v = np.frombuffer(f, 'u1').reshape(-1, 3).mean(0).astype(int); verde = '0x%02X%02X%02X' % tuple(v)
fc = (f"[1:v]scale={W}:{H},setsar=1,format=rgb24[bg];"
      f"[0:v]fps=30,scale={W}:{H},chromakey={verde}:0.14:0.05,despill=type=green:mix=0.6:expand=0.1,format=yuva420p[al];"
      f"[bg][al]overlay=0:0:shortest=1,subtitles=/tmp/_sub.ass[s];[s][2:v]overlay=50:150,format=yuv420p,setsar=1[v0];"
      f"[3:v]scale={W}:{H},setsar=1,fps=30,format=yuv420p,fade=in:st=0:d=0.4[o];[v0][o]concat=n=2:v=1:a=0[v];"
      f"[0:a]apad=pad_dur=4,atrim=0:{dur + 4:.2f},afade=out:st={dur:.2f}:d=0.6,loudnorm=I=-14:TP=-1.5,aresample=48000[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-loop', '1', '-i', '/tmp/_parete.png', '-i', '/tmp/_logo.png',
                '-loop', '1', '-t', '4', '-i', G + 'chiusura-reel.png', '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
print(out, round(dur + 4, 1), 'verde', verde)
