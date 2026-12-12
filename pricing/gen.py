import csv,sys,re,json,os
import fn as a
src,out,brand,code,mj=sys.argv[1:6]
M=json.loads(mj)+[['.',None,None,os.environ.get('NOTE','淘宝上没查到同款')]]
W=json.loads(sys.argv[6]) if len(sys.argv)>6 else {}
rows=list(csv.DictReader(open(src,encoding='utf-8-sig')))
hdr=next(csv.reader(open(__file__.replace('p/gen.py','v2/sttropez.csv'),encoding='utf-8-sig')))
w=csv.writer(open(out,'w',encoding='utf-8-sig',newline='')); w.writerow(hdr)
for i,r in enumerate(rows,1):
    c=float(r['regcost']); n=r['name']; wgt=W.get(r['pde']) or a.wt(n)
    lo,hi,note=next((l,h,t) for p,l,h,t in M if re.search(p,n))
    floor=a.up(c,wgt,a.nice(a.price_at(c,wgt,.20)))
    import os; st=os.environ.get('ST','已核对可用 8 Dec')
    if hi:
        p=a.nice(a.price_at(c,wgt,.35))
        while p>hi and p-10>=floor: p-=10
        concl='可以卖'; main=f'{lo}–{hi}' if lo!=hi else str(hi)
        if p>hi: concl='比同行贵（底价）'; st+='（底价，Kelsie 定：照上）'
        elif a.real(c,wgt,p)<.3: concl='勉强（20%底价）' if p==floor else '可以卖（贴近同行）'
    else:
        p=a.nice(a.price_at(c,wgt,.40)); concl=os.environ.get('CONCL','没有同行，按约40%'); main=''
    p=max(p,floor)
    m1=round(a.real(c,wgt,p)*100); m2=round(a.real(c,wgt,p,2,.9)*100)
    stock=r['stock_level']+(' ETA '+r['eta'] if r['eta'] else '')+(f"（库存 {r['atp']}）" if r['stock_level']=='IS' and int(r['atp'])<20 else '')
    rrp=max(float(r['rrp'] or 0),float(r['csp'] or 0))
    w.writerow([brand,f'{code}{i:02d}',r['pde'],r['barcode'],n,'','',c,p,round(p*1.8),m1,note,'新品',st,m2,floor,main,concl,round(wgt,2),stock,rrp])
    print(r['pde'],n[:60],c,p,m1,m2,floor,round(wgt,2),round(p/4.39/float(rrp),2))
