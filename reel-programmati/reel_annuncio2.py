"""Reel 'Alvaro presenta un annuncio' v2: foto della casa a tutto schermo, Alvaro a mezzo busto scontornato
(sfondo verde HeyGen -> chroma key) in basso, sottotitoli sopra la testa con prezzi e misure in cifre,
logo, etichetta prezzo, chiusura con il sito.
Uso: python3 reel_annuncio2.py avatar_verde.mp4 script.txt "€ 640.000 · Bastia Umbra" out.mp4 foto1.jpg ...
script.txt: una frase per riga "parlato|sottotitolo" (il parlato serve per i tempi)."""
import sys, subprocess, re
from stile import chunks, fmt, ts

av, script_f, chip, out, *foto = sys.argv[1:]
righe = [l.split('|', 1) for l in open(script_f).read().strip().split('\n')]
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', av]))
n = len(foto); per = dur / n
import os
BW = int(os.environ.get('BUSTO_LARGHEZZA', '680')); BX = os.environ.get('BUSTO_X', 'W-w+150')

# sottotitoli: tempo di ogni frase proporzionale al parlato, testo mostrato con le cifre
ass = ["[Script Info]", "PlayResX: 1080", "PlayResY: 1920", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV",
       "Style: S,Montserrat,80,&H00FFFFFF,&H00141414,&H96000000,1,1,8,5,8,60,60,450", "", "[Events]",
       "Format: Layer, Start, End, Style, Text"]
tot_p = sum(len(p) for p, _ in righe); t = 0.2; disp = dur - 0.4
for parlato, mostra in righe:
    dfr = disp * len(parlato) / tot_p
    ck = chunks(mostra); tot = sum(len(' '.join(c)) + 4 for c in ck)
    for c in ck:
        d = dfr * (len(' '.join(c)) + 4) / tot
        ass.append(r"Dialogue: 0,%s,%s,S,{\fad(60,0)}%s" % (ts(t), ts(t + d), fmt(c)))
        t += d
open('annuncio2.ass', 'w').write('\n'.join(ass) + '\n')

from PIL import Image, ImageDraw, ImageFont
f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf', 46)
try: f.set_variation_by_name('Bold')
except Exception: pass
w = int(f.getlength(chip)) + 70
im = Image.new('RGBA', (w, 92), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((0, 0, w - 1, 91), 46, fill=(219, 156, 18, 255))
d.text((35, 18), chip, font=f, fill=(31, 31, 31, 255)); im.save('chip.png')
# sfumatura scura in basso e in alto per leggibilità
g = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
for y in range(1920):
    a = 0
    if y < 420: a = int(110 * (1 - y / 420))
    if y > 700: a = max(a, int(150 * min(1, (y - 700) / 700)))
    gd.line([(0, y), (1079, y)], fill=(10, 10, 10, a))
g.save('sfumatura.png')

# colore del verde preso dal video
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1', '-i', av, '-frames:v', '1', 'verde.png'], check=True)
px = Image.open('verde.png').convert('RGB').getpixel((40, 40)); verde = '0x%02X%02X%02X' % px

inp = ['-i', av, '-i', 'logo-250.png', '-i', 'chip.png', '-i', 'sfumatura.png', '-loop', '1', '-t', '4', '-i', 'outro.png']
for p in foto:
    inp += ['-loop', '1', '-t', f'{per:.3f}', '-i', p]
fc = []; fr = int(per * 30)
for i in range(n):
    k = 5 + i
    fc.append(f"[{k}:v]scale=1300:2311:force_original_aspect_ratio=increase,crop=1300:2311,"
              f"zoompan=z='1+0.07*on/{fr}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,"
              f"trim=duration={per:.3f},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[p{i}]")
fc.append(''.join(f'[p{i}]' for i in range(n)) + f"concat=n={n}:v=1:a=0[foto]")
fc.append(f"[foto]null[fs]")
fc.append(f"[0:v]fps=30,chromakey={verde}:0.16:0.06,despill=type=green,scale={BW}:-1,format=yuva420p[busto]")
fc.append(f"[fs][busto]overlay={BX}:H-h:shortest=1,setsar=1[x1]")
fc.append(f"[x1][1:v]overlay=36:120[x2];[x2][2:v]overlay=W-w-50:300[x3];[x3]subtitles=annuncio2.ass,format=yuv420p,setsar=1[v3]")
fc.append(f"[4:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=in:st=0:d=0.4[o];[v3][o]concat=n=2:v=1:a=0[v]")
fc.append(f"[0:a]apad=pad_dur=4,atrim=0:{dur + 4:.2f},afade=out:st={dur:.2f}:d=0.6,loudnorm=I=-14:TP=-1.5,aresample=48000[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '160k',
                '-bsf:v', 'h264_metadata=sample_aspect_ratio=1/1', '-aspect', '9:16', '-movflags', '+faststart', out], check=True)
print(out, round(dur + 4, 1), 'verde', verde)
