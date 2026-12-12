import os,re
from PIL import Image,ImageDraw,ImageFont,ImageChops
PF='/System/Library/AssetsV2/com_apple_MobileAsset_Font7/3419f2a427639ad8c8e139149a287865a90fa17e.asset/AssetData/PingFang.ttc'
def f(s,i=7): return ImageFont.truetype(PF,s,index=i)
def mark(im,col):
    d=ImageDraw.Draw(im); s=max(22,int(im.width*0.024)); d.text((int(im.width*0.03),int(im.height*0.008)),'Kiki2U家｜澳洲直邮',font=f(s,11),fill=col,stroke_width=3,stroke_fill='white'); return im
def parse_ing(brief):
    out=[];cur=None;on=False
    for l in open(brief,encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('## '): on='全成分' in l; continue
        if not on: continue
        if l.startswith('### '): cur=[re.sub(r'\s*\(source.*','',l[4:]).strip(),[]]; out.append(cur); continue
        m=re.match(r'(\d+) (.+)',l)
        if m and cur: cur[1].append((m.group(1),m.group(2)))
    return out
def split_en_cn(t):
    if t.endswith('EDTA 二钠'): return t[:-len('EDTA 二钠')].strip(),'EDTA 二钠'
    if t=='CI 77891 CI 77891': return 'CI 77891','CI 77891'
    m=re.search(r'[一-鿿（α-ω]',t)
    # find the first CJK/（ char that starts the Chinese name
    for i,ch in enumerate(t):
        if '一'<=ch<='鿿' or ch=='（' or (ch in 'αβ' and i>0 and t[i-1]==' '): 
            j=t.rfind(' ',0,i)
            # keep tokens like "EDTA 二钠", "CI 77891 CI 77891"
            return t[:j].strip() if j>0 else t, t[j:].strip() if j>0 else ''
    h=t.split(' '); n=len(h)//2
    return ' '.join(h[:n]),' '.join(h[n:])
def ing_pages(bg,box,title,items,col,acc,per=20):
    pages=[]; n=(len(items)+per-1)//per; per=(len(items)+n-1)//n
    for p in range(n):
        im=Image.open(bg).convert('RGBA'); Wd,Ht=im.size; x0,y0,x1,y1=[int(v) for v in (box[0]*Wd,box[1]*Ht,box[2]*Wd,box[3]*Ht)]
        d=ImageDraw.Draw(im); t=title+('（%d/%d）'%(p+1,n) if n>1 else ''); tf=f(40,11); d.text((x0+34,y0+26),t,font=tf,fill=acc)
        d.line((x0+34,y0+86,x1-34,y0+86),fill=acc,width=3)
        chunk=items[p*per:(p+1)*per]; rh=(y1-y0-120)/max(len(chunk),12); y=y0+104
        for no,tx in chunk:
            en,cn=split_en_cn(tx); cy=int(y+rh/2)
            r=19; d.ellipse((x0+34,cy-r,x0+34+2*r,cy+r),fill=acc); nf=f(22,11); w=d.textlength(no,font=nf); d.text((x0+34+r-w/2,cy-15),no,font=nf,fill='white')
            ef=f(29,7); cf=f(29,11); mw=x1-x0-150
            if d.textlength(en,font=ef)+d.textlength(cn,font=cf)+24<=mw:
                d.text((x0+90,cy-18),en,font=ef,fill=col); d.text((x0+90+d.textlength(en,font=ef)+24,cy-18),cn,font=cf,fill=acc)
            else:
                ef2=f(23,7); cf2=f(23,11)
                while d.textlength(en,font=ef2)>mw and ef2.size>15: ef2=f(ef2.size-1,7)
                while d.textlength(cn,font=cf2)>mw and cf2.size>15: cf2=f(cf2.size-1,11)
                d.text((x0+90,cy-28),en,font=ef2,fill=col); d.text((x0+90,cy+1),cn,font=cf2,fill=acc)
            y+=rh
        pages.append(im.convert('RGB'))
    return pages
def tile(path,sz):
    im=Image.open(path).convert('RGB'); bb=ImageChops.difference(im,Image.new('RGB',im.size,'white')).point(lambda v:255 if v>18 else 0).getbbox(); im=im.crop(bb) if bb else im; im.thumbnail((sz-14,sz-14),Image.LANCZOS)
    t=Image.new('RGBA',(sz,sz),(0,0,0,0)); ImageDraw.Draw(t).rounded_rectangle((0,0,sz-1,sz-1),radius=22,fill='white'); t.paste(im,((sz-im.width)//2,(sz-im.height)//2)); return t
def sheet(ims,o,cols,w):
    ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]; h=max(i.height for i in ims); r=(len(ims)+cols-1)//cols
    s=Image.new('RGB',(cols*w,r*h),'white')
    for k,i in enumerate(ims): s.paste(i,((k%cols)*w,(k//cols)*h))
    s.save(o,quality=88)
