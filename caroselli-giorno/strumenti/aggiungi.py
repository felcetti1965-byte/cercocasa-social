import os, sys
import json, subprocess, glob, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import importlib; P = importlib.import_module(sys.argv[1]).P
SRC=sys.argv[2]; REPO=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../..")); DST=f"{REPO}/caroselli-giorno"
musica=sorted(f for f in os.listdir(REPO) if f.endswith(".mp3") and "67sec" not in f)
cal=json.load(open(f"{DST}/calendario.json")); gia={c["data"] for c in cal}
for k,p in enumerate(P):
    if p["data"] in gia: continue
    i=p["id"]; cart=f"{DST}/{i}"; os.makedirs(cart,exist_ok=True); imgs=[]
    for n,f in enumerate(sorted(glob.glob(f"{SRC}/{i}_*.png")),1):
        Image.open(f).convert("RGB").save(f"{cart}/{n:02d}.jpg",quality=90); imgs.append(f"{i}/{n:02d}.jpg")
    durate=[3]+[4.5]*(len(imgs)-1); args=[]; filt=[]
    for n,(im,du) in enumerate(zip(imgs,durate)):
        args+=["-loop","1","-t",str(du),"-i",f"{DST}/{im}"]
        filt.append(f"[{n}:v]scale=1080:1350,pad=1080:1920:0:285:color=0x08647B,setsar=1,fps=30,format=yuv420p[v{n}]")
    tot=sum(durate)
    filt.append("".join(f"[v{n}]" for n in range(len(imgs)))+f"concat=n={len(imgs)}:v=1:a=0[v]")
    filt.append(f"[{len(imgs)}:a]atrim=0:{tot},afade=t=out:st={tot-1.5}:d=1.5,volume=0.6,aresample=48000[a]")
    subprocess.run(["ffmpeg","-y","-loglevel","error",*args,"-i",f"{REPO}/{musica[k%len(musica)]}","-filter_complex",";".join(filt),"-map","[v]","-map","[a]","-c:v","libx264","-preset","veryfast","-crf","23","-c:a","aac","-b:a","128k","-aspect","9:16","-movflags","+faststart","-shortest",f"{DST}/{i}.mp4"],check=True)
    ig=p["didascalia"].replace("\n🔎 Tutti gli annunci: link in bio","")+"\n🔎 Tutti gli annunci: link in bio\n\n"+p["hashtag"]
    fb=ig.replace("link in bio","www.cercocasaumbria.it").replace("in DM","in privato")
    cal.append(dict(data=p["data"],titolo=p["titolo"],immagini=imgs,video=f"{i}.mp4",testo=ig,testo_facebook=fb,instagram=None,facebook=None,tiktok=None))
cal.sort(key=lambda c:c["data"])
json.dump(cal,open(f"{DST}/calendario.json","w"),ensure_ascii=False,indent=2); open(f"{DST}/calendario.json","a").write("\n")
print(len(cal), cal[0]["data"], cal[-1]["data"])
