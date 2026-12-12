import csv,re,math,sys
R=4.39
def nice(p):
    p=int(round(p)); b=p-p%10
    return b+8 if p-b>=4 else b-2
def wt(name):
    m=re.search(r'([\d.]+)\s*(mL|g|kg|L|G|gm)\b',name,re.I)
    if not m: return 0.3 if re.search(r'Set|Kit|Trinity|Solutions|Pack 1|Starter',name) else 0.1
    v=float(m.group(1)); u=m.group(2).lower()
    g=v*1000 if u in('l','kg') else v
    return g/1000*1.12+0.04
def ship(w,q=1):
    bw=max(1.0,math.ceil(round((w*q+0.25)*10,6))/10)
    return (bw*9.1+1)*R, 24+math.ceil(round(max(0,bw-1)/0.5,6))*20
def real(c,w,p,q=1,d=1.0):
    rec=p*q*d*0.88; s,b=ship(w,q)
    net=s if rec>=500 else s-b
    return (rec-c*q*R-net)/rec
def price_at(c,w,m):
    s,b=ship(w); p=(c*R+s-b)/(1-m)/0.88
    if p*0.88>=500: p=(c*R+s)/(1-m)/0.88
    return p
def up(c,w,p,m=.2):
    while real(c,w,p)<m: p+=10
    return p
