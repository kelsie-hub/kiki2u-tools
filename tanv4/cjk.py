# Char-level fallback text drawing over Noto SC subset woff2 files (OFL, from npm @fontsource).
import os, json, glob, re
from PIL import ImageFont
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonts_dl')
_maps={}; _fonts={}
def _map(fam,w):
    k=(fam,w)
    if k in _maps: return _maps[k]
    cache=os.path.join(FD,f'{fam}-{w}.json')
    if os.path.exists(cache): m=json.load(open(cache))
    else:
        from fontTools.ttLib import TTFont
        m={}
        for p in glob.glob(os.path.join(FD,fam,'package','files',f'{fam}-*-{w}-normal.woff2'))+glob.glob(os.path.join(FD,fam,'package','files',f'{fam}-*-{w}-normal.woff2')):
            if not re.search(rf'{fam}-(\d+|latin|chinese-simplified)-{w}-normal',os.path.basename(p)) and not re.search(rf'{fam}-[a-z-]+-{w}-normal',os.path.basename(p)): continue
            for cp in TTFont(p).getBestCmap(): m.setdefault(str(cp),p)
        json.dump(m,open(cache,'w'))
    _maps[k]=m; return m
def font(p,s):
    k=(p,s)
    if k not in _fonts: _fonts[k]=ImageFont.truetype(p,s)
    return _fonts[k]
def runs(t,fam,w):
    m=_map(fam,w); out=[]
    for ch in t:
        p=m.get(str(ord(ch))) or '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
        if out and out[-1][0]==p: out[-1][1]+=ch
        else: out.append([p,ch])
    return out
def width(d,t,fam,w,s): return sum(d.textlength(r,font=font(p,s)) for p,r in runs(t,fam,w))
def text(d,xy,t,fam,w,s,fill,anchor='l'):
    x,y=xy; tw=width(d,t,fam,w,s)
    if anchor=='m': x-=tw/2
    elif anchor=='r': x-=tw
    for p,r in runs(t,fam,w):
        f=font(p,s); d.text((x,y),r,font=f,fill=fill,anchor='ls'); x+=d.textlength(r,font=f)
