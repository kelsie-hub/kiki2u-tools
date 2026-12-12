import os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W='work/ClearSkincare_08/'; O=W+'full/'; F=W+'final/'; S=W+'range/ClearSkincare_src/'
PF='/System/Library/AssetsV2/com_apple_MobileAsset_Font7/3419f2a427639ad8c8e139149a287865a90fa17e.asset/AssetData/PingFang.ttc'
def f(s,i=7): return ImageFont.truetype(PF,s,index=i)
NAVY=(16,62,140); BLUE=(20,117,222); SKY=(0,173,239); GREY=(70,90,120)
def tile(pde,sz,ours=False):
    im=Image.open((W+'src/extra2.jpg') if ours else S+pde+'/front.jpg').convert('RGB'); from PIL import ImageChops; bb=ImageChops.difference(im,Image.new('RGB',im.size,'white')).point(lambda v:255 if v>18 else 0).getbbox(); im=im.crop(bb) if bb else im; im.thumbnail((sz-14,sz-14))
    t=Image.new('RGBA',(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(t); d.rounded_rectangle((0,0,sz-1,sz-1),radius=22,fill='white')
    t.paste(im,((sz-im.width)//2,(sz-im.height)//2)); return t
def pill(d,x,y,t,font,fill,fg='white',pad=16):
    w=d.textlength(t,font=font); h=font.size+14; d.rounded_rectangle((x,y,x+w+2*pad,y+h),radius=h//2,fill=fill); d.text((x+pad,y+5),t,font=font,fill=fg); return x+w+2*pad
RANGE=[('194012','STEP 1','洁面 Cleanse','温和乳酸洁面啫喱 / 8%甘醇酸洁面啫喱','链接01',0),
 ('194015','STEP 2','爽肤水 Tone','2%烟酰胺保湿爽肤水 / 2%水杨酸净肤水','链接01',0),
 ('194018','STEP 3','精华 Serum','本品 1% 铜胜肽精华 · 早晚都能用','链接08',1),
 ('194040','STEP 4','面霜和眼部 Moisturise','保湿霜、啫喱面霜、眼霜、眼部凝胶','链接02 · 04',0),
 ('193711','STEP 5','白天防晒 Sunscreen','防晒乳 SPF50+','链接07',0),
 ('194047','每周','每周 1–2 次 Weekly','12%甘醇酸 / 8%水杨酸护理液、磨砂膏','链接05',0),
 ('194043','底妆','BB 霜 BB Cream','BB 霜 3 款','链接06',0)]
CMP=[('194018','1% 铜胜肽精华','本品 · 链接08','想要舒缓保湿的日常护理','早晚',1),
 ('194038','10% 烟酰胺精华','链接03','在意油光、毛孔','早晚',0),
 ('194020','维C精华','链接03','想要好气色','早上 · 之后涂防晒',0),
 ('194021','3% 传明酸精华','链接03','想要清透感','早晚 · 白天涂防晒',0),
 ('194029','多肽精华','链接03','想要弹润感','早晚',0),
 ('194035','5% 乳酸精华','链接03','皮肤摸着粗糙','晚上 · 白天涂防晒',0)]
def rows(bg,box,data,kind,foot):
    im=Image.open(O+bg+'.png').convert('RGBA'); Wd,Ht=im.size; x0,y0,x1,y1=[int(v) for v in (box[0]*Wd,box[1]*Ht,box[2]*Wd,box[3]*Ht)]
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov); n=len(data); fh=60 if foot else 0; rh=(y1-y0-fh)//n; k=rh/150
    for i,r in enumerate(data):
        y=y0+i*rh; ours=r[-1]
        d.rounded_rectangle((x0+10,y+6,x1-10,y+rh-6),radius=26,fill=(20,117,222,235) if ours else (255,255,255,170),outline=(255,255,255,255),width=2)
        ts=int(rh-28); ov.alpha_composite(tile(r[0],ts,ours),(x0+26,y+14)); tx=x0+26+ts+22; fg='white' if ours else NAVY; sub=(225,240,255) if ours else GREY
        if kind=='range':
            e=pill(d,tx,y+int(18*k),r[1],f(int(30*k),11),(255,255,255) if ours else BLUE,BLUE if ours else 'white')
            d.text((e+14,y+int(14*k)),r[2],font=f(int(42*k),11),fill=fg)
            d.text((tx,y+int(84*k)),r[3],font=f(int(32*k),7),fill=sub)
            lf=f(int(26*k),11); lw=d.textlength(r[4],font=lf); pill(d,x1-36-lw-32,y+int(18*k),r[4],lf,(255,255,255) if ours else (226,244,254),BLUE)
        else:
            d.text((tx,y+int(16*k)),r[1],font=f(int(38*k),11),fill=fg)
            lf=f(int(24*k),11); lw=d.textlength(r[2],font=lf); pill(d,x1-36-lw-32,y+int(18*k),r[2],lf,(255,255,255) if ours else (226,244,254),BLUE)
            d.text((tx,y+int(72*k)),r[3],font=f(int(30*k),7),fill=fg)
            d.text((tx,y+int(110*k)),'什么时候用：'+r[4],font=f(int(27*k),7),fill=sub)
    if foot:
        ff=f(30,11); w=d.textlength(foot,font=ff); d.text(((x0+x1-w)//2,y1-fh+12),foot,font=ff,fill=NAVY)
    return Image.alpha_composite(im,ov).convert('RGB')
def mark(im):
    d=ImageDraw.Draw(im); s=max(22,int(im.width*0.024)); d.text((int(im.width*0.03),int(im.height*0.008)),'Kiki2U家｜澳洲直邮',font=f(s,11),fill=NAVY,stroke_width=3,stroke_fill='white'); return im
os.makedirs(F,exist_ok=True)
out={}
B34=(0.035,0.19,0.965,0.86)
out['D11']=rows('BG_range',B34,RANGE,'range','这支精华是第 3 步，前后搭配看对应链接')
out['D12']=rows('BG_cmp',B34,CMP,'cmp','一次选 1–2 支，别同时叠太多')
out['M5_34']=out['D11'].copy()
out['M5_11']=rows('BG_range11',(0.035,0.2,0.965,0.85),RANGE[:5],'range','每周护理：链接05 · BB 霜：链接06')
for n in ['M1','M2','M3','M4','M6']:
    for s in ('34','11'): out[n+'_'+s]=Image.open(O+'%s_%s.png'%(n,s)).convert('RGB')
for n in ['D01','D02','D03','D04','D05','D06','D07','D08','D09','D10','D13','D14','D15','D16','D17']: out[n]=Image.open(O+n+'.png').convert('RGB')
out['SKU']=Image.open(O+'SKU.png').convert('RGB')
for n,im in out.items(): mark(im).save(F+n+'.jpg',quality=93)
def sheet(names,o,cols,w):
    ims=[out[n].resize((w,int(out[n].height*w/out[n].width))) for n in names]; h=max(i.height for i in ims); r=(len(ims)+cols-1)//cols
    s=Image.new('RGB',(cols*w,r*h),'white')
    for k,i in enumerate(ims): s.paste(i,((k%cols)*w,(k//cols)*h))
    s.save(o,quality=88)
sheet(['D11','D12','M5_11'],'crit/full_typeset.jpg',3,760)
sheet(['M1_34','M2_34','M3_34','M4_34','M5_34','M6_34'],F+'总览_主图.jpg',6,480)
sheet(['D%02d'%i for i in range(1,18)],F+'总览_详情.jpg',5,560)
