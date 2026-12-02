import re, subprocess
testi = open('testi-reel-avatar.txt').read().split('\n\n')[1:]
mappa = {}
for b in testi:
    r=b.strip().split('\n'); mappa[int(r[0].split('.')[0])]=' '.join(r[1:])
nomi={1:'chi-sono',2:'aste',3:'chi-compra',4:'chi-vende',5:'proprietari',6:'cerca-affitto'}
CHIAVI=set('umbria perugia terni spoleto foligno asta aste perizia cauzione prezzo banca documenti foto affitto affitti uppi cercocasa cercocasaumbria.it alvaro tre primo secondo terzo errori proprietario inquilino contratto canone concordato storie mercato'.split())
def chunks(t):
    out=[];cur=[]
    for p in t.split():
        cur.append(p)
        s=' '.join(cur)
        if len(s)>=16 or (re.search(r'[.,:?!]$',p) and len(s)>=8):
            out.append(cur);cur=[]
    if cur: out.append(cur)
    return out
def fmt(ws):
    o=[]
    for w in ws:
        base=re.sub(r'[^\wàèéìòù.]','',w.lower()).strip('.')
        W=w.upper()
        if base in CHIAVI or re.search(r'\d',w) or base.startswith('settantacinque') or base.startswith('dieci'):
            o.append(r'{\c&H129CDB&}'+W+r'{\c&HFFFFFF&}')
        else: o.append(W)
    return ' '.join(o)
def ts(s): return f"0:{int(s//60):02d}:{s%60:05.2f}"
for n,nome in nomi.items():
    src=f'/home/claude/avatar/orig/reel-avatar-{n}-{nome}.mp4'
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))
    ck=chunks(mappa[n]); tot=sum(len(' '.join(c))+5 for c in ck); t=0.25; disp=dur-0.5
    ass=["[Script Info]","PlayResX: 1080","PlayResY: 1920","WrapStyle: 0","","[V4+ Styles]",
     "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV",
     "Style: S,Montserrat,92,&H00FFFFFF,&H00141414,&H64000000,1,1,8,4,2,60,60,560","","[Events]","Format: Layer, Start, End, Style, Text"]
    for c in ck:
        d=disp*(len(' '.join(c))+5)/tot
        ass.append(r"Dialogue: 0,%s,%s,S,{\fad(60,0)\t(0,120,\fscx104\fscy104)\t(120,200,\fscx100\fscy100)}%s"%(ts(t),ts(t+d),fmt(c)))
        t+=d
    open(f'{nome}.ass','w').write('\n'.join(ass)+'\n')
    out=f'finali2/reel-avatar-{n}-{nome}.mp4'
    fc=(f"[0:v]subtitles={nome}.ass[s];[s][1:v]overlay=50:270[v0];"
        f"[2:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=in:st=0:d=0.4[o];"
        f"[v0]fps=30,format=yuv420p,setsar=1[v1];[v1][o]concat=n=2:v=1:a=0[v];"
        f"[0:a]apad=pad_dur=4,atrim=0:{dur+4:.2f},afade=out:st={dur:.2f}:d=0.6,loudnorm=I=-14:TP=-1.5,aresample=48000[a]")
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i','logo-190.png','-loop','1','-t','4','-i','outro.png',
        '-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','160k',
        '-bsf:v','h264_metadata=sample_aspect_ratio=1/1','-aspect','9:16','-movflags','+faststart',out],check=True)
    print(out)
