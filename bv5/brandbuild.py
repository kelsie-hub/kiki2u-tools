# Skincare v5 (10 Dec 2026): each brand in its own official-site look, built on official images.
# Layout follows each site: photo block + site-style text block + products on tiles. No shared look.
import os, sys, json, re
from PIL import Image, ImageDraw, ImageChops
S = os.path.dirname(os.path.abspath(__file__)); B0 = os.path.join(S, '..')
sys.path.insert(0, os.path.join(B0, 'tanv4')); import cjk; sys.path.insert(1, os.path.join(B0, 'lrp'))
OFF = os.path.join(B0, 'brand_off'); SRC = os.path.join(B0, 'lrp', 'src'); CUTS = os.path.join(B0, 'lrp', 'cutouts')
DATA = json.load(open(os.path.join(S, 'data.json')))
W, H = 750, 1000
INT = '/usr/share/fonts/opentype/inter/'
ENF = {'sans': INT + 'Inter-Regular.otf', 'sansm': INT + 'Inter-Medium.otf', 'sansl': INT + 'Inter-Light.otf', 'sansb': INT + 'InterDisplay-Bold.otf',
       'sansxl': INT + 'Inter-ExtraLight.otf' if os.path.exists(INT + 'Inter-ExtraLight.otf') else INT + 'Inter-Light.otf',
       'serif': '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf', 'serifi': '/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf',
       'serifb': '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'}
def ef(k, s): return cjk.font(ENF[k], s)

def oimg(b, n, crop=None):
    im = Image.open(os.path.join(OFF, b, n)).convert('RGB')
    if crop: im = im.crop((int(crop[0] * im.width), int(crop[1] * im.height), int(crop[2] * im.width), int(crop[3] * im.height)))
    return im
def cover(im, w, h, ax=.5, ay=.5):
    z = max(w / im.width, h / im.height); im = im.resize((int(im.width * z) + 1, int(im.height * z) + 1), Image.LANCZOS)
    x = int((im.width - w) * ax); y = int((im.height - h) * ay); return im.crop((x, y, x + w, y + h))
def fit(im, w, h):
    z = min(w / im.width, h / im.height); return im.resize((max(1, int(im.width * z)), max(1, int(im.height * z))), Image.LANCZOS)
def photo(c, b, spec, box):
    # spec = (file, crop or None, ay)
    x0, y0, x1, y1 = box; im = oimg(b.key, spec[0], spec[1] if len(spec) > 1 else None)
    c.paste(cover(im, x1 - x0, y1 - y0, .5, spec[2] if len(spec) > 2 else .5), (x0, y0))

def prod(k):
    p = os.path.join(CUTS, k + '_透明底.png')
    if os.path.exists(p):
        im = Image.open(p).convert('RGBA'); bb = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox(); im = im.crop(bb) if bb else im
        bg = Image.new('RGB', im.size, (255, 255, 255)); bg.paste(im, (0, 0), im); return bg
    im = Image.open(os.path.join(SRC, k + '_w.png')).convert('RGB')
    diff = ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).convert('L').point(lambda v: 255 if v > 12 else 0)
    bb = diff.getbbox(); return im.crop(bb) if bb else im
def tile(c, b, k, box, pad=14):
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(c)
    d.rounded_rectangle(box, b.r, fill=(255, 255, 255), outline=b.line, width=1) if b.r else d.rectangle(box, fill=(255, 255, 255), outline=b.line)
    im = fit(prod(k), x1 - x0 - 2 * pad, y1 - y0 - 2 * pad); c.paste(im, (x0 + (x1 - x0 - im.width) // 2, y0 + (y1 - y0 - im.height) // 2))

def wrap(d, t, fam, w, s, mw):
    out = []; cur = ''
    for ch in t:
        if cjk.width(d, cur + ch, fam, w, s) > mw and cur:
            if ch in '，。；、：）」' : cur += ch; out.append(cur); cur = ''; continue
            out.append(cur); cur = ch
        else: cur += ch
    if cur: out.append(cur)
    return out
def para(d, b, xy, t, s, mw, fill=None, w=None, lh=1.55, maxl=9, anchor='l'):
    x, y = xy; w = w or b.wb
    for i, ln in enumerate(wrap(d, t, b.fam, w, s, mw)[:maxl]):
        cjk.text(d, (x, y), ln, b.fam, w, s, fill or b.ink, anchor); y += int(s * lh)
    return y
def sp(d, xy, t, font, fill, tr=0, anchor='l'):
    x, y = xy; tw = sum(d.textlength(ch, font=font) + tr for ch in t) - tr
    if anchor == 'm': x -= tw / 2
    for ch in t: d.text((x, y), ch, font=font, fill=fill, anchor='ls'); x += d.textlength(ch, font=font) + tr

class Br:
    def __init__(s, **k): s.__dict__.update(k)
    def x0(s): return W / 2 if s.al == 'm' else s.mx
    def en(s, d, xy, t, size, fill=None, anchor=None):
        t = t.upper() if s.upper else t; sp(d, xy, t, ef(s.enf, size), fill or s.acc, s.tr if s.upper else 0, anchor or s.al)
    def h(s, d, xy, t, size, fill=None, anchor=None): cjk.text(d, xy, t, s.fam, s.wh, size, fill or s.ink, anchor or s.al)
    def t(s, d, xy, t, size, fill=None, anchor=None, w=None): cjk.text(d, xy, t, s.fam, w or s.wb, size, fill or s.ink, anchor or s.al)
    def logo(s, d, xy, fill=None, size=30): sp(d, xy, s.logot, ef(s.logof, size), fill or s.ink, s.logotr, 'm')
    def foot(s, d, fill=None): cjk.text(d, (W / 2, H - 26), 'Kiki2U家｜澳洲直邮', s.fam, s.wb, 17, fill or s.acc, 'm')
    def button(s, d, xy, t, anchor=None):
        # site-style button: RoC outline rect, BoJ dark filled rect, TO outline pill
        a = anchor or s.al; tw = cjk.width(d, t, s.fam, s.wb, 18) + 56; x, y = xy
        if a == 'm': x -= tw / 2
        if s.btn == 'fill': d.rectangle((x, y, x + tw, y + 46), fill=s.dark); cjk.text(d, (x + tw / 2, y + 30), t, s.fam, s.wb, 18, (255, 255, 255), 'm')
        elif s.btn == 'pill': d.rounded_rectangle((x, y, x + tw, y + 46), 23, outline=s.ink, width=2); cjk.text(d, (x + tw / 2, y + 30), t, s.fam, s.wb, 18, s.ink, 'm')
        else: d.rectangle((x, y, x + tw, y + 46), outline=s.ink, width=1); cjk.text(d, (x + tw / 2, y + 30), t, s.fam, s.wb, 18, s.ink, 'm')

STY = {
 'RoC': Br(key='RoC', name='RoC', fam='noto-sans-sc', wh=300, wb=400, ink=(16, 34, 46), acc=(98, 112, 122), bg=(255, 255, 255), bg2=(241, 243, 244), dark=(16, 34, 46),
           line=(222, 226, 229), enf='sansl', upper=True, tr=4, al='l', mx=56, r=0, btn='outline', logot='RoC', logof='serifb', logotr=0, bar=(16, 34, 46)),
 'BeautyOfJoseon': Br(key='BeautyOfJoseon', name='Beauty of Joseon', fam='noto-serif-sc', wh=400, wb=400, ink=(52, 38, 32), acc=(150, 112, 86), bg=(247, 241, 233), bg2=(252, 236, 238),
           dark=(46, 32, 26), line=(236, 226, 214), enf='serifi', upper=False, tr=0, al='m', mx=56, r=6, btn='fill', logot='BEAUTY OF JOSEON', logof='serif', logotr=4, bar=None),
 'TheOrdinary': Br(key='TheOrdinary', name='The Ordinary', fam='noto-sans-sc', wh=500, wb=400, ink=(17, 17, 17), acc=(110, 110, 110), bg=(255, 255, 255), bg2=(242, 242, 242),
           dark=(17, 17, 17), line=(232, 232, 232), enf='sansm', upper=False, tr=0, al='l', mx=48, r=0, btn='pill', logot='The Ordinary.', logof='sansb', logotr=0, bar=None),
}

def skus(L): return DATA[L['id']]['skus']
def pick(L, n):
    ks = L.get('show') or [k for k, _ in skus(L)]
    return ks[:n]

def s_main(b, L, sq=False):
    w, h = (800, 800) if sq else (W, H); c = Image.new('RGB', (w, h), b.bg); d = ImageDraw.Draw(c)
    ph = int(h * (.5 if sq else .54)); photo(c, b, L['hero'], (0, 0, w, ph))
    x = w / 2 if b.al == 'm' else b.mx; y = ph + (52 if sq else 62)
    from en_clean import clean_en; b.en(d, (x, y), clean_en(L['en']), 17); y += 56 if not sq else 50
    b.h(d, (x, y), L['h1'], 44 if not sq else 40); y += 46
    b.t(d, (x, y), L['h1s'], 20, b.acc); y += 26
    ks = pick(L, 4); n = len(ks); tw = (w - 2 * (b.mx if b.al != 'm' else 56) - (n - 1) * 14) // n; th = min(tw, (h - y - (96 if not sq else 40)))
    x0 = (b.mx if b.al != 'm' else 56)
    for i, k in enumerate(ks): tile(c, b, k, (x0 + i * (tw + 14), y + 10, x0 + i * (tw + 14) + tw, y + 10 + th))
    if not sq: d = ImageDraw.Draw(c); b.logo(d, (w / 2, h - 52), b.ink, 28); cjk.text(d, (w / 2, h - 20), 'Kiki2U家｜澳洲直邮', b.fam, b.wb, 16, b.acc, 'm')
    return c

def s_brand(b, L):
    br = BRAND[b.key]; c = Image.new('RGB', (W, H), b.bg2 if b.key != 'TheOrdinary' else b.bg); d = ImageDraw.Draw(c)
    photo(c, b, br['img'], (0, 0, W, 340)); x = b.x0(); y = 404
    b.en(d, (x, y), 'About ' + b.name if not b.upper else 'ABOUT ' + b.name, 17); y += 54
    b.h(d, (x, y), br['h'], 38); y += 34
    y = para(d, b, (x if b.al != 'm' else W / 2, y + 12), br['one'], 20, W - 2 * 56, b.acc, anchor=b.al, maxl=3) + 8
    for yr, t in br['pts']:
        d.line((56, y, W - 56, y), fill=b.line, width=1); y += 48
        cjk.text(d, (56, y), yr, b.fam, 500 if b.fam == 'noto-sans-sc' else 600, 20, b.ink, 'l')
        para(d, b, (200, y), t, 19, W - 256, b.ink, maxl=2); y += 52
    b.foot(d); return c

def s_key(b, L):
    c = Image.new('RGB', (W, H), b.bg); d = ImageDraw.Draw(c); photo(c, b, L['key'], (0, 0, W, 470))
    x = b.x0(); y = 534; b.en(d, (x, y), L.get('key_en', 'Why you will love it'), 17); y += 54; b.h(d, (x, y), L['key_t'], 38)
    kf = DATA[L['id']]['keyfacts'][:4]; y += 36
    for i, (a, t) in enumerate(kf):
        cx = 48 + (i % 2) * 335; cy = y + (i // 2) * 166
        if b.key == 'TheOrdinary':
            d.rounded_rectangle((cx, cy, cx + 318, cy + 148), 0, fill=b.bg2)
        elif b.key == 'BeautyOfJoseon':
            d.rectangle((cx, cy, cx + 318, cy + 148), fill=b.bg2)
        else:
            d.rectangle((cx, cy, cx + 318, cy + 148), outline=b.line, width=1); d.line((cx, cy, cx + 44, cy), fill=b.ink, width=3)
        cjk.text(d, (cx + 20, cy + 46), a[:14], b.fam, 500 if b.fam == 'noto-sans-sc' else 600, 23, b.ink, 'l')
        fz = next((z for z in (17, 16, 15, 14, 13) if len(wrap(d, t, b.fam, b.wb, z, 280)) <= 3), 13)
        para(d, b, (cx + 20, cy + 84), t, fz, 280, b.acc, maxl=4, lh=1.4 if fz < 17 else 1.5)
    b.foot(d); return c

def s_choose(b, L):
    dd = DATA[L['id']]; cmp = dd['compare']; c = Image.new('RGB', (W, H), b.bg); d = ImageDraw.Draw(c)
    x = b.x0(); b.en(d, (x, 84), 'Find your match' if not b.upper else 'FIND YOUR MATCH', 17); b.h(d, (x, 138), (cmp.get('t') or '几款怎么选'), 40)
    b.t(d, (x, 178), (cmp.get('s') or ''), 19, b.acc)
    rows = cmp['rows']; n = len(rows); cols = cmp['cols']; y = 222
    rh = min(108, (H - 90 - y - 44) // max(n, 1)); nm = dict((k, v) for k, v in skus(L))
    cw0 = 250; cw = (W - 80 - cw0) // len(cols); d.rectangle((40, y, W - 40, y + 44), fill=b.dark if b.key != 'BeautyOfJoseon' else b.acc)
    cjk.text(d, (40 + cw0 / 2, y + 30), '款', b.fam, b.wb, 18, (255, 255, 255), 'm')
    for j, cn_ in enumerate(cols): cjk.text(d, (40 + cw0 + cw * j + cw / 2, y + 30), cn_, b.fam, b.wb, 18, (255, 255, 255), 'm')
    y += 44
    for i, (k, row) in enumerate(rows):
        if i % 2 == 1: d.rectangle((40, y, W - 40, y + rh), fill=b.bg2)
        d.line((40, y + rh, W - 40, y + rh), fill=b.line)
        try: im = fit(prod(k), 64, rh - 14); c.paste(im, (48 + (64 - im.width) // 2, y + (rh - im.height) // 2))
        except Exception: pass
        name = nm.get(k, '')
        lines = wrap(d, name, b.fam, 500 if b.fam == 'noto-sans-sc' else 600, 15, cw0 - 84)[:3]
        yy = y + rh / 2 - (len(lines) - 1) * 10 + 6
        for ln in lines: cjk.text(d, (122, yy), ln, b.fam, 500 if b.fam == 'noto-sans-sc' else 600, 15, b.ink, 'l'); yy += 20
        for j, v in enumerate(row):
            ls = wrap(d, str(v), b.fam, b.wb, 15, cw - 12)[:3]; yy = y + rh / 2 - (len(ls) - 1) * 10 + 6
            for ln in ls: cjk.text(d, (40 + cw0 + cw * j + cw / 2, yy), ln, b.fam, b.wb, 15, b.ink, 'm'); yy += 20
        y += rh
    b.foot(d); return c

def s_how(b, L):
    c = Image.new('RGB', (W, H), b.bg2 if b.key == 'BeautyOfJoseon' else b.bg); d = ImageDraw.Draw(c); photo(c, b, L['how'], (0, 0, W, 400))
    x = b.x0(); b.en(d, (x, 462), 'How to use' if not b.upper else 'HOW TO USE', 17); b.h(d, (x, 514), DATA[L['id']].get('dayt') or '怎么用', 38)
    y = 560
    for i, (a, t) in enumerate(DATA[L['id']]['day'][:5]):
        d.line((48, y, W - 48, y), fill=b.line); y += 40
        sp(d, (48, y + 4), f'0{i+1}', ef('sansl' if b.fam == 'noto-sans-sc' else 'serif', 30), b.acc)
        cjk.text(d, (104, y), a, b.fam, 500 if b.fam == 'noto-sans-sc' else 600, 20, b.ink, 'l')
        y2 = para(d, b, (250, y), t, 17, W - 300, b.ink, maxl=2, lh=1.45); y = max(y + 34, y2 - 6)
    b.foot(d); return c

def s_proof(b, L):
    c = Image.new('RGB', (W, H), b.bg); d = ImageDraw.Draw(c); photo(c, b, L['tex'], (0, 0, W, 360))
    x = b.x0(); pr = L.get('proof')
    if pr:
        b.en(d, (x, 422), 'Brand test results' if not b.upper else 'BRAND TEST RESULTS', 17); b.h(d, (x, 472), pr['t'], 36)
        b.t(d, (x, 506), '品牌官网公布的测试结果，是使用感受，个人感受会不同', 16, b.acc)
        y = 536
        for big, t in pr['items'][:4]:
            d.line((48, y, W - 48, y), fill=b.line); y += 66
            sp(d, (48, y), big, ef('sansl' if b.fam == 'noto-sans-sc' else 'serif', 46), b.ink)
            para(d, b, (230, y - 26), t, 19, W - 280, b.ink, maxl=2); y += 26
        cjk.text(d, (48, H - 66), '来源：' + pr['src'], b.fam, b.wb, 14, b.acc, 'l')
    else:
        f = DATA[L['id']]['facts'][:3]
        b.en(d, (x, 422), 'Know before you buy' if not b.upper else 'KNOW BEFORE YOU BUY', 17); b.h(d, (x, 472), L.get('proof_t', '买之前要知道'), 36)
        y = 510
        for a, t, src in f:
            d.line((48, y, W - 48, y), fill=b.line); y += 40
            cjk.text(d, (48, y), a, b.fam, 500 if b.fam == 'noto-sans-sc' else 600, 21, b.ink, 'l'); y += 34
            y = para(d, b, (48, y), t, 17, W - 96, b.ink, maxl=3, lh=1.5); cjk.text(d, (48, y), '来源：' + src[:40], b.fam, b.wb, 14, b.acc, 'l'); y += 22
    b.foot(d); return c

def s_why(b, L):
    c = Image.new('RGB', (W, H), b.bg2); d = ImageDraw.Draw(c)
    ks = pick(L, 6); n = len(ks); cols = 3 if n > 4 else n; rows = (n + cols - 1) // cols; tw = (W - 96 - (cols - 1) * 14) // cols; th = min(tw, 400 // rows)
    for i, k in enumerate(ks): tile(c, b, k, (48 + (i % cols) * (tw + 14), 60 + (i // cols) * (th + 14), 48 + (i % cols) * (tw + 14) + tw, 60 + (i // cols) * (th + 14) + th))
    y = 60 + rows * (th + 14) + 60; x = b.x0()
    b.en(d, (x, y), 'Why Kiki2U' if not b.upper else 'WHY KIKI2U', 17); b.h(d, (x, y + 52), '澳洲门店在售版，直邮到家', 36); y += 100
    pts = [f'{b.name} 官方正品，澳洲门店在售', '条码可查，发货前核对 EXP', '每款都有中英文全成分', DATA[L['id']]['warn'].split('；')[0]]
    for t in pts:
        d.line((48, y, W - 48, y), fill=b.line); y += 46; d.ellipse((50, y - 16, 60, y - 6), fill=b.acc)
        para(d, b, (76, y), t, 20, W - 130, b.ink, maxl=2); y += 22
    b.foot(d); return c

BRAND = {}
def build(L, out):
    b = STY[L['brand']]; os.makedirs(out, exist_ok=True)
    sc = [('主图01-3x4', s_main(b, L)), ('主图01-1x1', s_main(b, L, True)), ('详情01-认识品牌', s_brand(b, L)), ('详情02-重点', s_key(b, L)),
          ('详情03-怎么选', s_choose(b, L)), ('详情04-怎么用', s_how(b, L)), ('详情05-' + ('官网测试' if L.get('proof') else '要知道'), s_proof(b, L)),
          ('详情06-为什么在这里买', s_why(b, L))]
    for n, im in sc: im.convert('RGB').save(os.path.join(out, n + '.jpg'), quality=92)
    cs = Image.new('RGB', (4 * 240, 2 * 320), 'white')
    for i, (n, im) in enumerate(sc):
        t = im.copy(); t.thumbnail((240, 320)); cs.paste(t, ((i % 4) * 240, (i // 4) * 320))
    cs.save(os.path.join(out, '..', 'cs_' + L['id'] + '.jpg'), quality=82); return [n for n, _ in sc]
