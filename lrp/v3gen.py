# 吸引版 (v3) generator: hook-first screens in the brand's own palette, professional layout. Add-only. 8 Dec 2026.
# usage: python3 v3gen.py <listing ids>   (specs in v3_specs.py)
import os, sys
B0 = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(B0, '..', 'oral7', 'base.py')).read().replace("B = os.path.dirname(os.path.abspath(__file__))", "B = B0"))
sys.path.insert(0, B0)
import mk_ingr as M
from v3_specs import SPEC, PAL, PAL_BY
SRC = os.path.join(B0, 'src'); W, H = 1080, 1440
NOTE = '图为澳洲在售包装 · 示意图已标注 · 效果因人而异'

CUTS = os.path.join(B0, 'cutouts')
def cutout(k):
    # checked transparent cut-out (ChatGPT, 9 Dec), used as-is with its own alpha
    p = os.path.join(CUTS, k + '_透明底.png')
    if not os.path.exists(p): return None
    im = Image.open(p).convert('RGBA'); bb = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    return im.crop(bb) if bb else im
def cut(k):
    # v2 (9 Dec): NO white keying. Keep every original pixel; only trim the outer white margin.
    p = os.path.join(SRC, k + '_w.png')
    if not os.path.exists(p): return None
    im = Image.open(p).convert('RGB')
    from PIL import ImageChops
    diff = ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).convert('L').point(lambda v: 255 if v > 12 else 0)
    bb = diff.getbbox()
    if bb:
        m = 12; bb = (max(0, bb[0] - m), max(0, bb[1] - m), min(im.width, bb[2] + m), min(im.height, bb[3] + m)); im = im.crop(bb)
    return im
def card(c, im, box, pad=24, r=32):
    # white rounded card that hugs the photo, photo pasted unchanged inside it
    x0, y0, x1, y1 = box; bw, bh = x1 - x0 - 2 * pad, y1 - y0 - 2 * pad
    z = min(bw / im.width, bh / im.height); iw, ih = im.width * z, im.height * z
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    c.rect((cx - iw / 2 - pad, cy - ih / 2 - pad, cx + iw / 2 + pad, cy + ih / 2 + pad), r=r, fill=WHITE, shadow=True)
    c.paste(im, (cx - iw / 2, cy - ih / 2, cx + iw / 2, cy + ih / 2))
def blob(c, cx, cy, r, col): c.d.ellipse(((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S), fill=col)
def fit(c, s, w, wt, mx, mn=20):
    z = mx
    while z > mn and c.tw(s, F(wt, z)) > w: z -= 2
    return F(wt, z)

import research as RS, re
ICONS = ['drop', 'leaf', 'shield', 'spark', 'sun', 'mol']
def items_of(x):
    try: return M.auto_items(x) or []
    except Exception: return x.get('ingx') or []
def _cl(t, n=38):
    t = re.split(r'[。；]', t)[0]
    t = re.sub(r'（[^）]*）|\([^)]*\)', '', t)
    if len(t) <= n: return t
    cut = max(t.rfind(ch, 0, n) for ch in '，、,')
    return t[:cut] if cut > 12 else t[:n]

def auto(lid, L, sp):
    sp = dict(sp)
    pre = ''.join(ch for ch in lid if ch.isalpha())
    sp.setdefault('pal', PAL_BY.get(pre, 'lrp'))
    sp.setdefault('hero', next((x['k'] for x in L['skus'] if os.path.exists(os.path.join(SRC, x['k'] + '_w.png'))), L['skus'][0]['k']))
    sp.setdefault('hook1', L['title']); sp.setdefault('hook2', L.get('sub', ''))
    sp.setdefault('num', (str(len(L['skus'])), '款可选'))
    sp.setdefault('chips', [c[:9] for c in L.get('chips', [])][:3] or ['澳洲在售版', '条码可查', '发货核对 EXP'])
    sp.setdefault('bar', L.get('bar', ''))
    sp.setdefault('pain_t', '这些时候，你会需要它'); sp.setdefault('pain_s', L.get('scs') or L.get('sub', ''))
    if 'pains' not in sp:
        sc = L.get('scenes') or [(a, b) for x in L['skus'] for a, b in (x.get('scenes') or [])]
        sp['pains'] = [(ICONS[i % 6], a, b[:16]) for i, (a, b) in enumerate(sc[:4])]
    sp.setdefault('pain_fix', L.get('bar2') or L.get('bar', ''))
    if 'key3' not in sp:
        hit = {}
        for x in L['skus']:
            for r in RS.match(items_of(x)): hit.setdefault(r[0], [r, 0])[1] += 1
        top = sorted(hit.values(), key=lambda v: -v[1])[:3]
        sp['key3'] = [(r[2].split('（')[0], r[3].split('(')[0].strip(), _cl(r[5])) for r, _ in top] or [(a, '', b) for a, b in (L.get('keyfacts') or [])[:3]]
    sp.setdefault('key_t', '重点成分，各管一件事'); sp.setdefault('key_s', '研究和来源见「重要成分研究」图')
    sp.setdefault('free', (L.get('warn') or '仅限外用；用后不适请停用')[:30])
    sp.setdefault('first1', '刚开始用：先拿' + L['skus'][0]['cn'][:14]); sp.setdefault('first2', (L.get('bar2') or '')[:28])
    return sp

def build(lid, L, sp):
    sp = auto(lid, L, sp)
    p = PAL[sp['pal']]; MAIN, ACC, DEEP, ICE, HI = p['main'], p['acc'], p['deep'], p['ice'], p['hi']
    out = os.path.join(B0, 'out_v3', lid); os.makedirs(out, exist_ok=True)
    def shop(c, dark):
        c.pill((40, 30), SHOP, F('Bold', 24), bg=WHITE if dark else MAIN, fg=MAIN if dark else WHITE)
    def save(c, n): c.im.resize((c.w, c.h), Image.LANCZOS).save(os.path.join(out, n), quality=92)
    names = []
    # 1 hero
    def hero(w, h):
        big = h > 1100
        c = Canvas(w, h, bg=MAIN); shop(c, True)
        blob(c, w * 0.64, h * 0.52, min(w, h) * 0.40, ACC)
        c.text((60, 150), sp['hook1'], fit(c, sp['hook1'], w - 120, 'Black', 74 if big else 62), WHITE, anchor='lm')
        c.text((60, 245), sp['hook2'], fit(c, sp['hook2'], w - 120, 'Black', 62 if big else 52), HI, anchor='lm')
        c.text((60, 315), sp.get('brand_en', L.get('en', ''))[:60], F('Bold', 26), (230, 236, 246), anchor='lm')
        co = cutout(sp['hero']); im = cut(sp['hero']); y1 = h - (330 if big else 120)
        if co: c.paste(co, (int(w * 0.40), 360, w - 40, y1))
        elif im: card(c, im, (int(w * 0.40), 360, w - 40, y1), pad=30, r=40)
        n, u = sp['num']; bx, by = 230, (700 if big else 570)
        blob(c, bx, by, 150, WHITE)
        c.text((bx, by - 12), n, fit(c, n, 250, 'Black', 120, 40), MAIN, anchor='mm'); c.text((bx, by + 78), u, fit(c, u, 250, 'Black', 26, 16), DEEP, anchor='mm')
        if big:
            y = h - 300
            for x, a in zip([60, 400, 740], sp['chips'][:3]):
                c.rect((x, y, x + 290, y + 96), r=48, fill=WHITE, shadow=False); c.check(x + 46, y + 48, 22, ACC)
                c.text((x + 80, y + 48), a, fit(c, a, 195, 'Black', 28, 18), DEEP, anchor='mm' if False else 'lm')
            c.text((w / 2, h - 120), sp['bar'], fit(c, sp['bar'], w - 100, 'Bold', 30), WHITE, anchor='mm')
        c.text((w / 2, h - 40), '图为澳洲在售包装 · 效果因人而异', F('Regular', 20), (220, 228, 240), anchor='mm')
        return c
    save(hero(1080, 1440), '吸引版主图01-3x4.jpg'); save(hero(1080, 1080), '吸引版主图01-1x1.jpg'); names += ['吸引版主图01-3x4.jpg', '吸引版主图01-1x1.jpg']
    # 2 worries
    c = Canvas(W, H, bg=ICE); shop(c, False)
    c.text((W / 2, 150), sp['pain_t'], fit(c, sp['pain_t'], W - 100, 'Black', 64), DEEP, anchor='mm')
    c.text((W / 2, 225), sp['pain_s'], fit(c, sp['pain_s'], W - 100, 'Bold', 32), MAIN, anchor='mm')
    for i, (ic, a, b) in enumerate(sp['pains'][:4]):
        x = 60 + (i % 2) * 490; y = 300 + (i // 2) * 470
        c.rect((x, y, x + 470, y + 440), r=36, fill=WHITE); M.icon(c, ic, x + 235, y + 140, 80)
        c.text((x + 235, y + 285), a, fit(c, a, 430, 'Black', 44), DEEP, anchor='mm'); c.text((x + 235, y + 350), b, fit(c, b, 430, 'Bold', 28, 18), GREY, anchor='mm')
    c.rect((60, 1260, W - 60, 1360), r=50, fill=MAIN, shadow=False)
    c.text((W / 2, 1310), sp['pain_fix'], fit(c, sp['pain_fix'], W - 160, 'Black', 38), WHITE, anchor='mm')
    c.text((W / 2, H - 30), NOTE, F('Regular', 20), GREY, anchor='mm'); save(c, '吸引版详情01-烦恼.jpg'); names.append('吸引版详情01-烦恼.jpg')
    # 3 key 3
    c = Canvas(W, H, bg=DEEP); shop(c, True)
    c.text((W / 2, 150), sp['key_t'], fit(c, sp['key_t'], W - 100, 'Black', 66), WHITE, anchor='mm')
    c.text((W / 2, 225), sp['key_s'], fit(c, sp['key_s'], W - 100, 'Bold', 32), (190, 205, 230), anchor='mm')
    y = 300
    for n, a, b in sp['key3'][:3]:
        if not n: continue
        c.rect((60, y, W - 60, y + 290), r=36, fill=tuple(min(255, v + 22) for v in DEEP), shadow=False)
        c.text((100, y + 150), n, fit(c, n, 320, 'Black', 110, 40), HI, anchor='lm')
        c.text((450, y + 105), a, fit(c, a, W - 560, 'Black', 40, 24), WHITE, anchor='lm'); M.wwrap(c, (450, y + 150), b, F('Bold', 27), W - 560, (210, 222, 240), 1.4)
        y += 315
    c.rect((60, y + 10, W - 60, y + 110), r=50, fill=WHITE, shadow=False)
    c.text((W / 2, y + 60), sp['free'], fit(c, sp['free'], W - 160, 'Black', 34), DEEP, anchor='mm')
    c.text((W / 2, H - 30), '成分以澳洲包装为准 · 研究和来源见「重要成分研究」图', F('Regular', 20), (170, 185, 215), anchor='mm'); save(c, '吸引版详情02-重点成分.jpg'); names.append('吸引版详情02-重点成分.jpg')
    # 4 chooser (rows = products)
    skus = {s['k']: s for s in L['skus']}
    if L.get('compare'): cols = L['compare']['cols'][:4]; rows = [(k, v[:4]) for k, v in L['compare']['rows'] if k in skus]
    else: cols = ['规格', '适合']; rows = [(s['k'], [s.get('size', '').split('·')[0].strip(), (s.get('who') or [''])[0]]) for s in L['skus']]
    rows = rows[:7]
    if len(rows) >= 2:
        c = Canvas(W, H, bg=WHITE); shop(c, False)
        t = f'{len(L["skus"])} 款怎么选？一张表看懂'
        c.text((W / 2, 140), t, fit(c, t, W - 100, 'Black', 60), DEEP, anchor='mm')
        x0 = 330; cw = (W - 40 - x0) / max(len(cols), 1)
        c.rect((40, 200, W - 40, 260), r=20, fill=MAIN, shadow=False)
        c.text((185, 230), '商品', F('Black', 26), WHITE, anchor='mm')
        for j, cn in enumerate(cols): c.text((x0 + j * cw + cw / 2, 230), cn, fit(c, cn, cw - 10, 'Black', 26, 16), WHITE, anchor='mm')
        rh = min(210, (1170 - 280) / len(rows)); y = 275
        for i, (k, vals) in enumerate(rows):
            c.rect((40, y, W - 40, y + rh - 10), r=18, fill=ICE if i % 2 == 0 else (250, 251, 253), shadow=False)
            im = cut(k)
            if im: card(c, im, (48, y + 4, 147, y + rh - 14), pad=6, r=12)
            nm = skus[k]['cn']; M.wwrap(c, (155, y + 18), nm, fit(c, nm[:7], 170, 'Black', 28, 18), 170, DEEP, 1.25)
            for j, v in enumerate(vals): M.wwrap(c, (x0 + j * cw + 10, y + rh / 2 - 22), str(v), fit(c, str(v)[:6], cw - 20, 'Bold', 28, 16), cw - 20, (50, 60, 80), 1.3)
            y += rh
        c.rect((60, 1190, W - 60, 1370), r=30, fill=MAIN, shadow=False)
        c.text((W / 2, 1250), sp['first1'], fit(c, sp['first1'], W - 160, 'Black', 38), WHITE, anchor='mm')
        c.text((W / 2, 1315), sp['first2'], fit(c, sp['first2'], W - 160, 'Bold', 30), (225, 233, 245), anchor='mm')
        c.text((W / 2, H - 30), '图为澳洲在售包装 · 以实际收到为准', F('Regular', 20), GREY, anchor='mm'); save(c, '吸引版详情03-怎么选.jpg'); names.append('吸引版详情03-怎么选.jpg')
    # 5 day
    day = sp.get('day') or L.get('day') or []
    if not day and '→' in sp.get('pain_fix', ''):
        st = [x.strip() for x in sp['pain_fix'].split('→') if x.strip()][:4]
        day = [(f'步骤 {i + 1}', x) for i, x in enumerate(st)]; sp.setdefault('day_t', '怎么用')
    if day:
        c = Canvas(W, H, bg=ICE); shop(c, False)
        t = sp.get('day_t', '一天怎么用'); c.text((W / 2, 150), t, fit(c, t, W - 100, 'Black', 70), DEEP, anchor='mm')
        c.text((W / 2, 225), '随手几步，变成每天的好习惯', F('Bold', 32), MAIN, anchor='mm')
        y = 300; c.d.line((150 * S, 330 * S, 150 * S, 1250 * S), fill=tuple(min(255, v + 120) for v in MAIN), width=6 * S)
        for a, b in day[:4]:
            blob(c, 150, y + 100, 26, MAIN); c.rect((210, y, W - 60, y + 210), r=30, fill=WHITE)
            c.text((250, y + 60), a, fit(c, a, W - 340, 'Black', 38), DEEP, anchor='lm'); M.wwrap(c, (250, y + 100), b, F('Bold', 27), W - 340, GREY, 1.4); y += 240
        c.text((W / 2, H - 30), L.get('warn', '仅限外用；用后不适请停用')[:40], F('Regular', 20), GREY, anchor='mm'); save(c, '吸引版详情04-一天.jpg'); names.append('吸引版详情04-一天.jpg')
    # 6 why here
    c = Canvas(W, H, bg=DEEP); shop(c, True)
    c.text((W / 2, 150), '为什么在 Kiki2U家 买', F('Black', 62), WHITE, anchor='mm')
    c.text((W / 2, 225), '澳洲门店直发，看得见的放心', F('Bold', 32), (190, 205, 230), anchor='mm')
    y = 300
    for a, b in [('澳洲门店在售版', '和澳洲门店货架上同款'), ('条码可查', '每个 SKU 图都印了条码'), ('发货前核对 EXP', '临期不发'), ('门店真人答疑', '用法不清楚，直接问我们')]:
        c.rect((60, y, W - 60, y + 200), r=30, fill=tuple(min(255, v + 22) for v in DEEP), shadow=False); c.check(140, y + 100, 36, HI)
        c.text((210, y + 75), a, F('Black', 44), WHITE, anchor='lm'); c.text((210, y + 140), b, F('Bold', 28), (200, 215, 238), anchor='lm'); y += 225
    c.text((W / 2, H - 30), '图为澳洲在售包装 · 以实际收到为准', F('Regular', 20), (170, 185, 215), anchor='mm'); save(c, '吸引版详情05-为什么在这里买.jpg'); names.append('吸引版详情05-为什么在这里买.jpg')
    md = [f'# {L["title"]} · 吸引版（8 Dec 2026 加，只加不换）', '', f'**{sp["hook1"]} {sp["hook2"]}**', '', '## ' + sp['pain_t'], ''] + [f'- {a}：{b}' for _, a, b in sp['pains']] + ['', sp['pain_fix'], '', '## ' + sp['key_t'], ''] + [f'- **{n}** {a}：{b}' for n, a, b in sp['key3']] + ['', sp['free'], '', '## 怎么选', '', sp['first1'], sp['first2'], '', '图：' + '、'.join(names)]
    open(os.path.join(out, f'{L["file"]}_吸引版文案.md'), 'w', encoding='utf-8').write('\n'.join(md))
    return names

if __name__ == '__main__':
    got = M.find_listings()
    import roc_listings as _R
    for _v in vars(_R).values():
        if isinstance(_v, list) and _v and isinstance(_v[0], dict) and 'skus' in _v[0]:
            for _L in _v: got.setdefault(_L['id'], ('roc_listings', _L))
    for lid in sys.argv[1:]:
        m, L = got[lid]; print(lid, build(lid, L, SPEC.get(lid, {})))
    open(os.path.join(B0, 'out_v3', 'all_text.txt'), 'a', encoding='utf-8').write('\n'.join(ALL_TEXT) + '\n')
