import re, subprocess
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
CHIAVI=set('casale pietra bastia assisi giardino seimila quattrocento seicentoquarantamila camere ingressi porticato umbria perugia terni spoleto foligno asta aste perizia cauzione prezzo banca documenti foto affitto affitti uppi cercocasa cercocasaumbria.it alvaro tre primo secondo terzo errori proprietario inquilino contratto canone concordato storie mercato'.split())
