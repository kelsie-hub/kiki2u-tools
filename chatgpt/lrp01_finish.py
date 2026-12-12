import os,glob
from PIL import Image,ImageDraw
from finish_lib import *
W='work/LRP_01/'; O=W+'tpl/'; F=W+'final_tpl/'; R=W+'refs/'; os.makedirs(F,exist_ok=True)
NAVY=(12,52,120); BLUE=(0,113,188)
out={}
for p in sorted(glob.glob(O+'*.png')):
    n=os.path.basename(p)[:-4]
    if n.startswith('BG'): continue
    out[n]=Image.open(p).convert('RGB')
CMP=[('balm40','B5+ 舒缓霜 40mL','干到很干、局部粗糙的地方；随身带小支','每天 2 次，脸和身体都能用'),
 ('balm100','B5+ 舒缓霜 100mL','全家一起用；身体大面积涂','每天 2 次，洗完澡趁微湿涂'),
 ('spray','B5 舒缓喷雾 100mL','背部等大面积、不方便涂的地方','离皮肤 15 cm 喷，闭上眼睛和嘴'),
 ('serum','B5 精华 30mL','脸常常发干、上妆卡粉；10% 维生素B5','早晚洗完脸 2 到 3 滴，再涂面霜'),
 ('mask','B5 舒缓面膜 5 片','想在家放松一下的晚上','敷 15 分钟，取下后轻拍到吸收')]
im=Image.open(O+'BG_cmp.png').convert('RGBA'); Wd,Ht=im.size; x0,y0,x1,y1=int(.05*Wd),int(.235*Ht),int(.95*Wd),int(.945*Ht)
ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov); fh=70; rh=(y1-y0-fh)//5
for i,(pk,nm,who,how) in enumerate(CMP):
    y=y0+i*rh; d.rounded_rectangle((x0+8,y+6,x1-8,y+rh-6),radius=26,fill=(255,255,255,185),outline=(255,255,255,255),width=2)
    ts=rh-28; ov.alpha_composite(tile(R+pk+'.jpg',ts),(x0+24,y+14)); tx=x0+24+ts+26
    d.text((tx,y+22),nm,font=f(46,11),fill=NAVY)
    d.text((tx,y+88),'适合：'+who,font=f(31,7),fill=(30,40,60))
    d.text((tx,y+134),'怎么用：'+how,font=f(31,7),fill=BLUE)
ft='霜更滋润；喷雾不用手碰，适合大面积'; ff=f(34,11); w=d.textlength(ft,font=ff); d.text(((x0+x1-w)//2,y1-fh+14),ft,font=ff,fill=NAVY)
out['D12']=Image.alpha_composite(im,ov).convert('RGB')
ing=parse_ing('brief_lrp01_b.md'); names=['B5+ 舒缓霜 Cicaplast Baume B5+','B5 舒缓喷雾 Cicaplast B5 Spray','B5 精华 Cicaplast B5 Serum','B5 舒缓面膜 Cicaplast B5 Masque']; k=0
for (ttl,items),nm,bg in zip(ing,names,'ABCD'):
    for pg in ing_pages(O+'BG_ing%s.png'%bg,(0.055,0.41 if bg in 'AB' else 0.36,0.945,0.95),nm,items,(30,40,60),BLUE,per=14 if bg in 'AB' else 16):
        out['D20'+'abcdefghij'[k]]=pg; k+=1
for n,im in out.items(): mark(im,NAVY).save(F+n+'.jpg',quality=93)
dn=sorted(n for n in out if n.startswith('D'))
sheet([out[n] for n in ['M1_34','M2_34','M3_34','M4_34','M5_34','M6_34']],F+'总览_主图.jpg',6,480)
sheet([out[n] for n in dn],F+'总览_详情.jpg',7,400)
sheet([out[n] for n in ['D03','D05','D09','M6_34','D12']+[x for x in dn if x.startswith('D20')]],'crit/lrp_fin.jpg',5,560)
sheet([out['M4_11']],'crit/lrp_m411.jpg',1,600)
print(len(out),dn)
