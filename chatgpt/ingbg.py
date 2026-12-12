import sys,os,base64,time
from concurrent.futures import ThreadPoolExecutor
sys.argv=['x','NONE']
import medi01_full as m, lrp01_full as l
g=m.g
def P(prod,stuff,edge): return ('图上文字只用：「全成分」「中英对照」。画面：全成分屏的底图。左上角是两行很大的立体渐变标题，第一行「全成分」，第二行「中英对照」，只占画面左边 55% 的宽度和上方 24% 的高度。右上角（右边 42%、上方 26% 以内）放'+prod+'，站在小玻璃展台上，照真实包装原样画，旁边摆着'+stuff+'，像大牌广告的成分静物。画面 27% 到 96% 的高度是一整块很大的竖向磨砂玻璃面板（半透明乳白，圆角，'+edge+'，占画面宽度 92%），面板里面完全空白，不放任何文字、图标或商品。除了标题两行以外，整张图不出现任何别的文字。这一屏不要出现任何人物。')
J=[('m','BG_ingA',P('深棕色罐子金色盖子的 DEEP VITA C PAD','一小枝带叶子的橙黄色沙棘果、两片金黄色圆形棉片和几滴金色精华液','细金边'),m.PK[:1]),
   ('m','BG_ingB',P('银白加棕色的 DEEP PEPTIDE RADIANCE MASK 面膜袋','一团乳白色乳霜质地、一片展开的白色面膜布和几颗金色分子球','细金边'),m.PK[1:]),
   ('l','BG_ingA',P('白色蓝字的 Cicaplast Baume B5+ 100mL 软管','一抹白色厚霜、一片带水珠的绿色积雪草叶和几颗清透水珠','细亮边'),[l.R+'balm100.jpg']),
   ('l','BG_ingB',P('白色的 Cicaplast B5 Spray 100mL 喷雾瓶','细细的水雾、一片带水珠的绿色积雪草叶和几颗清透水珠','细亮边'),[l.R+'spray.jpg']),
   ('l','BG_ingC',P('白色滴管瓶 Cicaplast B5 Serum 30mL','一滴清透的精华液、一个大的透明水珠和细小气泡','细亮边'),[l.R+'serum.jpg']),
   ('l','BG_ingD',P('白色的 Cicaplast B5 Masque 面膜袋','一片展开的白色面膜布、一片带水珠的绿色积雪草叶和几颗清透水珠','细亮边'),[l.R+'mask.jpg'])]
def one(j):
    b,n,p,pk=j
    if b=='m': head=m.head(True); refs=[m.T+'主图3x4_01_SwisseCoQ10.jpg']+m.ANCH+pk; O=m.O; tag='medi01'
    else: head=l.HEAD; refs=[l.T+'主图3x4_01_SwisseCoQ10.jpg',l.CS+'M2_34.png',l.CS+'D04.png']+pk; O=l.O; tag='lrp01'
    f=O+'/%s.png'%n
    if os.path.exists(f): return n,'skip'
    for k in range(3):
        try:
            d=g.call({'model':'gpt-image-2.6-sunburst','quality':'high','size':'1152x1536','refs':refs},head+p,m.K)
            open(f,'wb').write(base64.b64decode(d['data'][0]['b64_json']))
            open(m.H+'/ledger.txt','a').write('%s\t%s\t%s-ingbg-%s\n'%(time.strftime('%H:%M:%S'),O,tag,n)); return b+n,'ok'
        except Exception as e: err=str(e)[:200]
    return b+n,'ERR '+err
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(one,J): print(*r)
