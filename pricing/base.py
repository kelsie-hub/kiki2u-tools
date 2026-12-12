import csv,sys
R=4.39
def nice(p):
    p=int(round(p)); b=p-p%10
    return b+8 if p-b>=4 else b-2
def price_at(cost,m):
    p=(cost*R+21)/(1-m)/0.88
    if p*0.88>=500: p=(cost*R+45)/(1-m)/0.88
    return p
def real(cost,p,q=1,disc=1.0):
    rec=p*q*disc*0.88; sh=21 if rec<500 else 45
    return (rec-cost*q*R-sh)/rec
rows=list(csv.DictReader(open('dl/api.csv',encoding='utf-8-sig')))
if __name__=='__main__':
    b=sys.argv[1]
    for r in rows:
        if r['brand']==b:
            c=float(r['cost']); 
            print(r['pde'],r['name'][:55].ljust(55),c,r['csp'],'| 20%',nice(price_at(c,.2)),'35%',nice(price_at(c,.35)),'45%',nice(price_at(c,.45)),'| csp*6.2',round(float(r['csp'] or 0)*6.2))
