import csv,re,json,collections
import fn as a
A=list(csv.reader(open('../v2/aunz.csv',encoding='utf-8-sig')))
D=list(csv.reader(open('../dv_prices.csv',encoding='utf-8-sig')))
liveA={182:118,188:178,203:148,225:168,227:118,243:168,246:168,248:118}
liveD={2:128,3:128,4:128,5:128,6:168,8:128,16:108,17:148,18:108,19:118,20:158,21:98,22:108,23:108,24:158,37:118,38:158,39:78,41:148}
skipD={13,16,23}
def fam(n):
    n=re.sub(r'\(Pump\)|Pump|Tub|for .*?(?=\d)|with .*?(?=\d)','',n)
    n=re.sub(r'\s*[\d.]+\s*(mL|g|kg|L|ml)\b.*','',n,flags=re.I)
    return re.sub(r'\s+',' ',n).strip()
def size(n):
    m=re.search(r'([\d.]+)\s*(mL|g|kg|L|ml)\b',n); v=float(m.group(1)); return v*1000 if m.group(2).lower() in('l','kg') else v
out=[]
for nm,T,live,skip in (('DV',D,liveD,skipD),('QV',A,liveA,set())):
    G=collections.defaultdict(list)
    for i,r in enumerate(T[1:],2):
        if nm=='QV' and not r[0].startswith('Ego'): continue
        if i in skip or not re.search(r'[\d.]+\s*(mL|g|kg|L)\b',r[4]): continue
        try: rrp=float(r[20])
        except: continue
        G[fam(r[4])].append((size(r[4]),i,r,rrp))
    for f,L in G.items():
        if len(L)<2: continue
        L.sort(key=lambda x:x[0])
        for sz,i,r,rrp in L:
            cur=live.get(i,int(float(r[8]))); c=float(r[7]); w=float(r[18])
            t=rrp*6.2; t=t+15 if t<100 else t; new=max(cur,a.nice(t))
            pr=new*.88-c*a.R-(a.ship(w)[0]-a.ship(w)[1])
            print(nm,i,r[2],f[:38],int(sz),'rrp',rrp,'cur',cur,'→',new,'*' if new!=cur else '',f'¥{pr:.0f} {pr/(new*.88):.0%}')
            if new!=cur:
                out.append((nm,i,[[str(new),str(round(new*1.8)),str(round(a.real(c,w,new)*100)),r[11],'新品',f'已核对可用 9 Dec（Kelsie：按 RRP 比例定，由 ¥{cur} 调高；比同行贵）',str(round(a.real(c,w,new,2,.9)*100))]]))
        print()
json.dump(out,open('ladder.json','w'),ensure_ascii=False)
print(len(out))
