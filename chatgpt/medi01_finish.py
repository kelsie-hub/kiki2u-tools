import os,glob
from PIL import Image
from finish_lib import *
W='work/Medicube_01/'; O=W+'tpl/'; F=W+'final_tpl/'; os.makedirs(F,exist_ok=True)
BR=(96,52,20); GOLD=(150,96,30)
out={}
for p in sorted(glob.glob(O+'*.png')):
    n=os.path.basename(p)[:-4]
    if n.startswith('_') or n.startswith('BG'): continue
    out[n]=Image.open(p).convert('RGB')
ing=parse_ing('brief_medicube01_b.md'); names=['A. 维C爽肤棉片 Deep Vita C Pad','B. 胜肽弹润面膜 Deep Peptide Radiance Mask']; k=0
for (ttl,items),nm,bg in zip(ing,names,'AB'):
    for pg in ing_pages(O+'BG_ing%s.png'%bg,(0.05,0.315,0.95,0.955),nm,items,(50,35,25),GOLD,per=16):
        out['D16%s'%'abcdefghij'[k]]=pg; k+=1
for n,im in out.items(): mark(im,BR).save(F+n+'.jpg',quality=93)
dn=sorted(n for n in out if n.startswith('D'))
sheet([out[n] for n in ['M1_34','M2_34','M3_34','M4_34','M5_34','M6_34']],F+'总览_主图.jpg',6,480)
sheet([out[n] for n in dn],F+'总览_详情.jpg',6,470)
sheet([out[n] for n in ['D01','D02','D05','D09','D11','D18','M5_34','M2_34']],'crit/medi_redo.jpg',8,400)
sheet([out[n] for n in dn if n.startswith('D16')],'crit/medi_ing.jpg',5,640)
print(len(out),dn)
