import csv,re,sys,collections
import fn as a
files={'aunz':'../v2/aunz.csv','small':'../v2/small.csv','kr':'../v2/kr.csv','kr2':'../v2/kr2.csv','roc':'../roc_prices.csv','dv':'../dv_prices.csv','st':'../v2/sttropez.csv','lt':'../v2/lovingtan.csv','tan':'../v2/selftan.csv'}
def size(n):
    m=re.search(r'([\d.]+)\s*(mL|g|kg|L|ml)\b',n)
    if not m: return None
    v=float(m.group(1)); u=m.group(2).lower()
    return v*1000 if u in('l','kg') else v
for k,f in files.items():
    R=list(csv.reader(open(f,encoding='utf-8-sig')))[1:]
    grp=collections.defaultdict(list)
    for i,r in enumerate(R,2):
        try: c=float(r[7]); p=float(r[8]); w=float(r[18])
        except: continue
        if r[13].startswith(('不上架','例外')): continue
        rec=p*.88; s,b=a.ship(w); pr=rec-c*a.R-(s-b if rec<500 else s); m=pr/rec
        sz=size(r[4]); base=re.sub(r'\s*[\d.]+\s*(mL|g|kg|L|ml)\b.*','',r[4]).strip()
        if sz: grp[base].append((sz,p,i,r[2],c))
        if m<.30:
            p35=a.nice(a.price_at(c,w,.35))
            print(k,i,r[2],r[4][:55],'w',w,'c',c,'p',int(p),f'{m:.0%}','¥%.0f'%pr,'→35%:',p35,'| mkt',r[16])
    for b_,L in grp.items():
        L.sort()
        for x,y in zip(L,L[1:]):
            if x[0]<y[0] and x[1]>=y[1]: print('INV',k,b_[:50],x,y)
