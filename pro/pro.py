# Claude professional information screens (12 Dec 2026): full, legible, numbers large. 1080x1440.
import sys, json
SP='/tmp/claude-0/-home-user/a37f2d08-9a7d-57f5-af76-8485b00e789e/scratchpad'
sys.path.insert(0, SP+'/tanv4'); import cjk
from PIL import Image, ImageDraw, ImageFilter
W, H = 1080, 1440; M = 70
SANS, SERIF = 'noto-sans-sc', 'noto-serif-sc'
PLAY = '/tmp/fnt/fontsource-playfair-display-5.3.1/package/files/playfair-display-latin-%s-normal.woff2'
def T(d, xy, t, s, fill, w=400, a='l', fam=SANS): cjk.text(d, xy, t, fam, w, s, fill, a)
def TW(d, t, s, w=400, fam=SANS): return cjk.width(d, t, fam, w, s)
def wrap(d, t, s, mw, w=400, fam=SANS):
    import re as _re
    out, cur = [], ''
    for tok in _re.findall(r"[A-Za-z0-9][A-Za-z0-9.+%/'’-]*|\n|.", t, _re.S):
        if tok == '\n': out.append(cur); cur = ''; continue
        if TW(d, cur + tok, s, w, fam) > mw and cur:
            if tok in '，。；、）％%：': cur += tok; out.append(cur); cur = ''; continue
            out.append(cur.rstrip()); cur = tok.lstrip()
        else: cur += tok
    if cur: out.append(cur)
    return out
def para(d, x, y, t, s, mw, fill, w=400, lh=1.5, fam=SANS):
    for ln in wrap(d, t, s, mw, w, fam): T(d, (x, y + s), ln, s, fill, w, fam=fam); y += int(s * lh)
    return y
class Th:
    def __init__(s, **k): s.__dict__.update(k)
def ST(th): return getattr(th, 'style', 'soft')
def TF(th): return SANS if ST(th) == 'clean' else SERIF
def canvas(th):
    c = Image.new('RGB', (W, H), th.bg); d = ImageDraw.Draw(c)
    if ST(th) == 'clean':
        c.paste(th.bg, (0, 0, W, H))
        ov = Image.new('L', (W, H), 0); od = ImageDraw.Draw(ov)
        for (bx, by, br, ba) in [(900, 420, 260, 150), (150, 760, 300, 140), (880, 1080, 240, 150), (300, 300, 160, 110)]:
            od.ellipse((bx - br, by - br, bx + br, by + br), fill=ba)
        ov = ov.filter(ImageFilter.GaussianBlur(90))
        fade = Image.new('L', (W, H), 255); fd = ImageDraw.Draw(fade)
        for yy in range(160):
            fd.line([(0, yy), (W, yy)], fill=int(255 * yy / 160)); fd.line([(0, H - 1 - yy), (W, H - 1 - yy)], fill=int(255 * yy / 160))
        from PIL import ImageChops
        c.paste((255, 255, 255), (0, 0), ImageChops.multiply(ov, fade))
        return c, ImageDraw.Draw(c)
    for y in range(H):
        k = y / H; d.line([(0, y), (W, y)], fill=tuple(int(th.bg[i] * (1 - k) + th.bg2[i] * k) for i in range(3)))
    return c, d
def header(c, d, th, label, title, sub=None, num=None):
    if ST(th) == 'clean' and num and num != '01':
        f = cjk.font('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 30)
        d.rounded_rectangle((M, 70, M + 96, 126), 28, fill=th.deep); d.text((M + 48, 98), num, font=f, fill=(255, 255, 255), anchor='mm')
        d.text((M + 120, 98), label.upper(), font=cjk.font('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 28), fill=th.acc2, anchor='lm')
        d.line([(M + 130 + d.textlength(label.upper(), font=cjk.font('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 28)), 98), (W - M, 98)], fill=th.acc, width=2)
        sz = 76
        while TW(d, title, sz, 900, SANS) > W - 2 * M and sz > 44: sz -= 4
        T(d, (M, 150 + sz), title, sz, th.deep, 900)
        y = 150 + sz + 40
        if sub: y = para(d, M, y, sub, 34, W - 2 * M, th.acc2, 700) + 10
        return y + 24
    if ST(th) == 'clean':
        sz = 84
        while TW(d, title, sz, 900, SANS) > W - 2 * M and sz > 50: sz -= 4
        hh = 150 + sz + 56
        band = Image.new('RGB', (W, hh), th.deep); bd = ImageDraw.Draw(band)
        for x in range(W):
            k = x / W; bd.line([(x, 0), (x, hh)], fill=tuple(int(th.deep[i] * (1 - k) + th.acc[i] * k * 0.9 + th.deep[i] * k * 0.1) for i in range(3)))
        sh = Image.new('L', (W, hh), 0); sd = ImageDraw.Draw(sh)
        sd.polygon([(W * 0.45, 0), (W * 0.62, 0), (W * 0.5, hh), (W * 0.33, hh)], fill=60); sd.ellipse((W - 380, -260, W + 160, 160), fill=70)
        band.paste((255, 255, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(40)))
        mk = Image.new('L', (W, hh), 0); ImageDraw.Draw(mk).rounded_rectangle((0, -60, W, hh), 46, fill=255)
        c.paste(band, (0, 0), mk); d = ImageDraw.Draw(c); d.line([(60, hh + 9), (W - 60, hh + 9)], fill=(255, 255, 255), width=3)
        T(d, (M, 62), th.shop, 26, (220, 236, 250), 500)
        f = cjk.font('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 26)
        d.text((M, 122), label.upper(), font=f, fill=(255, 255, 255), anchor='ls')
        if num: d.text((W - M, 122), num, font=f, fill=(255, 255, 255), anchor='rs')
        T(d, (M, 150 + sz), title, sz, (255, 255, 255), 900)
        y = hh + 44
        if sub: y = para(d, M, y, sub, 36, W - 2 * M, th.acc2, 700) + 10
        return y + 20
    T(d, (M, 64), th.shop, 26, th.mute, 500)
    d.text((M, 150), label.upper(), font=cjk.font(PLAY % 500, 30), fill=th.acc, anchor='ls')
    lw = d.textlength(label.upper(), font=cjk.font(PLAY % 500, 30)); 
    if num: d.text((W - M, 150), num, font=cjk.font(PLAY % 500, 30), fill=th.acc, anchor='rs')
    sz = 92
    while TW(d, title, sz, 700, SERIF) > W - 2 * M and sz > 56: sz -= 4
    T(d, (M, 150 + 40 + sz), title, sz, th.ink, 700, fam=SERIF)
    y = 150 + 40 + sz + 30
    if sub: y = para(d, M, y, sub, 36, W - 2 * M, th.acc2, 500) + 6
    d.line([(M, y + 14), (W - M, y + 14)], fill=th.acc, width=3)
    return y + 50
def footer(d, th, note=None):
    if ST(th) == 'clean' and not globals().get('LAST'):
        if note: T(d, (W - M, H - 40), note, 22, th.mute, 400, 'r')
        return
    d.rectangle((0, H - 96, W, H), fill=th.deep)
    T(d, (M, H - 36), th.shop, 30, (255, 255, 255), 700)
    if note: T(d, (W - M, H - 38), note, 24, (225, 238, 250), 400, 'r')
def card(c, box, fill=(255, 255, 255), r=28, sh=True):
    x0, y0, x1, y1 = box
    th = globals().get('CUR')
    if th is not None and ST(th) == 'clean':
        w_, h_ = x1 - x0, y1 - y0; rr = min(r, 30, h_ // 2)
        sm = Image.new('L', (w_ + 120, h_ + 120), 0); ImageDraw.Draw(sm).rounded_rectangle((60, 74, w_ + 60, h_ + 68), rr, fill=95)
        c.paste(th.acc2, (x0 - 60, y0 - 60), sm.filter(ImageFilter.GaussianBlur(22)))
        if fill != (255, 255, 255):
            ImageDraw.Draw(c).rounded_rectangle(box, rr, fill=fill)
            gm = Image.new('L', (w_, h_), 0); ImageDraw.Draw(gm).rounded_rectangle((0, 0, w_, h_ // 2), rr, fill=46)
            c.paste((255, 255, 255), (x0, y0), gm); return
        gm = Image.new('L', (w_, h_), 0); ImageDraw.Draw(gm).rounded_rectangle((0, 0, w_ - 1, h_ - 1), rr, fill=236)
        c.paste((255, 255, 255), (x0, y0), gm)
        tint = Image.new('L', (w_, h_), 0); td = ImageDraw.Draw(tint)
        for yy in range(h_): td.line([(0, yy), (w_, yy)], fill=int(26 * (yy / h_)))
        tm = Image.new('L', (w_, h_), 0); ImageDraw.Draw(tm).rounded_rectangle((0, 0, w_ - 1, h_ - 1), rr, fill=255)
        from PIL import ImageChops
        c.paste(th.acc, (x0, y0), ImageChops.multiply(tint, tm))
        dd = ImageDraw.Draw(c); dd.rounded_rectangle(box, rr, outline=(255, 255, 255), width=3)
        if h_ > 70: dd.rounded_rectangle((x0 + 16, y0 + rr // 2 + 4, x0 + 24, y1 - rr // 2 - 4), 4, fill=th.acc)
        return
    if sh:
        s = Image.new('L', (x1 - x0 + 80, y1 - y0 + 80), 0); ImageDraw.Draw(s).rounded_rectangle((40, 48, x1 - x0 + 40, y1 - y0 + 44), r, fill=70)
        c.paste((40, 80, 140), (x0 - 40, y0 - 40), s.filter(ImageFilter.GaussianBlur(18)))
    ImageDraw.Draw(c).rounded_rectangle(box, r, fill=fill)
def pack(c, path, crop, box):
    im = Image.open(path).convert('RGB')
    if crop: im = im.crop(crop)
    x0, y0, x1, y1 = box; z = min((x1 - x0) / im.width, (y1 - y0) / im.height)
    im = im.resize((int(im.width * z), int(im.height * z)), Image.LANCZOS)
    card(c, (x0, y0, x1, y1)); c.paste(im, (x0 + (x1 - x0 - im.width) // 2, y0 + (y1 - y0 - im.height) // 2))
def bignum(d, th, x, y, n, lab, w):
    sz = 96
    while TW(d, n, sz, 700, SERIF) > w - 30 and sz > 50: sz -= 6
    T(d, (x, y + sz), n, sz, th.acc2, 900 if ST(th) == 'clean' else 700, fam=TF(th))
    return para(d, x, y + sz + 18, lab, 30, w - 30, th.ink, 500, 1.35)
def podium(c, th, P, box):
    x0, y0, x1, y1 = box; im = Image.open(P.get('cut') or P['photo'])
    if im.mode != 'RGBA': return pack(c, P['photo'], P.get('crop'), box)
    im = im.crop(im.getbbox()); ph = y1 - y0 - 90; z = min((x1 - x0 - 40) / im.width, ph / im.height)
    im = im.resize((int(im.width * z), int(im.height * z)), Image.LANCZOS); cx = (x0 + x1) // 2; by = y0 + ph
    gl = Image.new('L', (x1 - x0 + 200, 520), 0); ImageDraw.Draw(gl).ellipse((40, 40, x1 - x0 + 160, 480), fill=150)
    c.paste((255, 255, 255), (x0 - 100, by - 420), gl.filter(ImageFilter.GaussianBlur(50)))
    ew = int((x1 - x0) * 0.98); eh = 84
    sm = Image.new('L', (ew + 120, eh + 140), 0); ImageDraw.Draw(sm).ellipse((60, 80, ew + 60, eh + 100), fill=120)
    c.paste(th.deep, (cx - ew // 2 - 60, by - eh // 2 - 60), sm.filter(ImageFilter.GaussianBlur(24)))
    dd = ImageDraw.Draw(c)
    dd.ellipse((cx - ew // 2, by - eh // 2 + 22, cx + ew // 2, by + eh // 2 + 22), fill=tuple(int(v * 0.55 + 255 * 0.45) for v in th.acc))
    dd.ellipse((cx - ew // 2, by - eh // 2, cx + ew // 2, by + eh // 2), fill=(250, 253, 255), outline=(255, 255, 255), width=4)
    hl = Image.new('L', (ew, eh), 0); ImageDraw.Draw(hl).ellipse((ew * 0.08, eh * 0.12, ew * 0.6, eh * 0.62), fill=110)
    c.paste(th.bg2, (cx - ew // 2, by - eh // 2), hl.filter(ImageFilter.GaussianBlur(10)))
    rf = im.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, im.width, min(im.height, 70))); a = rf.split()[3]
    fade = Image.new('L', rf.size, 0); fd = ImageDraw.Draw(fade)
    for yy in range(rf.height): fd.line([(0, yy), (rf.width, yy)], fill=int(70 * (1 - yy / rf.height)))
    from PIL import ImageChops
    c.paste(rf.convert('RGB'), (cx - im.width // 2, by - 6), ImageChops.multiply(a, fade))
    sh = Image.new('L', (im.width + 80, 60), 0); ImageDraw.Draw(sh).ellipse((30, 14, im.width + 50, 46), fill=120)
    c.paste((30, 60, 110), (cx - im.width // 2 - 40, by - 34), sh.filter(ImageFilter.GaussianBlur(10)))
    c.paste(im, (cx - im.width // 2, by - im.height - 2), im)
def s_numbers(th, P, o):
    if ST(th) == 'clean':
        c, d = canvas(th); y = header(c, d, th, 'At a glance', P['name'], P['en'], '01')
        pw = 400; podium(c, th, P, (W - M - pw, y - 10, W - M, y + 560)); d = ImageDraw.Draw(c)
        cw = W - 2 * M - pw - 20
        for i, (n, lab) in enumerate(P['nums'][:3]):
            yy = y + i * 186; card(c, (M, yy, M + cw, yy + 168)); d = ImageDraw.Draw(c)
            sz = 100
            while TW(d, n, sz, 900) > 250 and sz > 56: sz -= 4
            T(d, (M + 44, yy + 88 + sz * 0.36), n, sz, th.acc2, 900)
            ls = wrap(d, lab, 30, cw - 44 - 290 - 30, 700); ty = yy + 88 - len(ls) * 21
            for ln in ls: T(d, (M + 44 + 290, ty + 30), ln, 30, th.ink, 700); ty += 42
        y += 572; cw = (W - 2 * M + 20) // 4
        for i, (n, lab) in enumerate(P['nums'][3:7]):
            x = M + i * cw; card(c, (x, y, x + cw - 20, y + 204)); d = ImageDraw.Draw(c)
            sz = 60
            while TW(d, n, sz, 900) > cw - 76 and sz > 36: sz -= 4
            T(d, (x + 40, y + 30 + sz), n, sz, th.acc2, 900); para(d, x + 40, y + 30 + sz + 16, lab, 25, cw - 76, th.ink, 700, 1.35)
        y += 228
        for t in P['lines']:
            d.ellipse((M, y + 12, M + 16, y + 28), fill=th.acc); y = para(d, M + 34, y, t, 28, W - 2 * M - 34, th.ink, 700, 1.35) + 6
        footer(d, th, P.get('src')); c.save(o, quality=95, subsampling=0); return
    c, d = canvas(th); y = header(c, d, th, 'At a glance', P['name'], P['en'], '01')
    pw = 340; pack(c, P['photo'], P.get('crop'), (W - M - pw, y, W - M, y + 470))
    cw = (W - 2 * M - pw - 40) // 2
    for i, (n, lab) in enumerate(P['nums'][:4]):
        bignum(d, th, M + (i % 2) * cw, y + (i // 2) * 255, n, lab, cw)
    y += 495; cw = (W - 2 * M) // 3
    for i, (n, lab) in enumerate(P['nums'][4:7]):
        x = M + i * cw; card(c, (x, y, x + cw - 20, y + 225), sh=False); bignum(d, th, x + 26, y + 4, n, lab, cw - 60)
    y += 250
    for t in P['lines']: 
        d.ellipse((M, y + 12, M + 14, y + 26), fill=th.acc); y = para(d, M + 30, y, t, 29, W - 2 * M - 30, th.ink, 500, 1.4) + 8
    footer(d, th, P.get('src')); c.save(o, quality=95, subsampling=0)
def photo_h(ph):
    if not ph: return 0
    im = Image.open(ph['img']); cr = ph.get('crop') or (0, 0) + im.size
    w = ph.get('w', W - 2 * M); return int(w * (cr[3] - cr[1]) / (cr[2] - cr[0])) + 64
def photo(c, th, y, ph):
    im = Image.open(ph['img']).convert('RGB')
    if ph.get('crop'): im = im.crop(tuple(ph['crop']))
    w = ph.get('w', W - 2 * M); h = int(w * im.height / im.width); im = im.resize((w, h), Image.LANCZOS); x = (W - w) // 2
    sh = Image.new('L', (W, h + 80), 0); ImageDraw.Draw(sh).rounded_rectangle((x + 6, 26, x + w - 6, h + 40), 34, fill=70)
    c.paste(th.deep, (0, y - 10), sh.filter(ImageFilter.GaussianBlur(18)))
    mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=255)
    c.paste(im, (x, y), mk); d = ImageDraw.Draw(c); d.rounded_rectangle((x, y, x + w - 1, y + h - 1), 34, outline=(255, 255, 255), width=4)
    if ph.get('cap'): T(d, (W - M, y + h + 34), ph['cap'], 22, th.mute, 400, 'r')
    return y + h + 64
def s_ingr(th, P, g, n, o):
    global H
    H = 1440 + photo_h(g.get('img'))
    c, d = canvas(th); y = header(c, d, th, 'Key ingredient', g['cn'], g['en'], '%02d' % n)
    if g.get('img'): y = photo(c, th, y, g['img']); d = ImageDraw.Draw(c)
    pw = 250; pack(c, g.get('photo') or P['photo'], P.get('crop'), (W - M - pw, y, W - M, y + 290))
    tw = W - 2 * M - pw - 40
    if g.get('big'): T(d, (M, y + 130), g['big'][0], 130, th.acc2, 900 if ST(th) == 'clean' else 700, fam=TF(th)); para(d, M, y + 160, g['big'][1], 32, tw, th.ink, 500); 
    y += 315
    for lab, txt in [('它做什么', g['what']), ('研究怎么说', g['study'])]:
        lines = wrap(d, txt, 36, W - 2 * M - 80); hh = 92 + len(lines) * 52 + 18
        card(c, (M, y, W - M, y + hh)); d.rounded_rectangle((M + 36, y + 30, M + 36 + TW(d, lab, 30, 700) + 40, y + 82), 26, fill=th.acc2)
        T(d, (M + 56, y + 67), lab, 30, (255, 255, 255), 700); para(d, M + 40, y + 98, txt, 36, W - 2 * M - 80, th.ink, 400, 1.45)
        y += hh + 22
    y = para(d, M, y, '来源：' + g['src'], 28, W - 2 * M, th.ink, 500)
    para(d, M, y + 8, '研究为公开文献摘要，不是本产品的测试结果', 26, W - 2 * M, th.mute, 400)
    footer(d, th); c.save(o, quality=95, subsampling=0); H = 1440
def s_rows(th, label, title, sub, num, rows, o, note=None, hl=None, colw=300, fs=34, img=None):
    global H
    H = 1440 + photo_h(img)
    c, d = canvas(th); y = header(c, d, th, label, title, sub, num)
    if img: y = photo(c, th, y, img); d = ImageDraw.Draw(c)
    avail = H - 96 - 30 - y - (70 if note else 0)
    fs = 44
    while True:
        hs = [max(len(wrap(d, b, fs, W - 2 * M - colw - 70)), len(wrap(d, a, fs, colw - 30, 700))) * int(fs * 1.45) for a, b in rows]
        pad = (avail - sum(hs) - 14 * len(rows)) // len(rows)
        if pad >= 36 or fs <= 26: break
        fs -= 2
    pad = max(28, min(pad, 110))
    for i, (a, b) in enumerate(rows):
        hh = hs[i] + pad; on = hl is not None and i == hl
        card(c, (M, y, W - M, y + hh), fill=th.acc2 if on else (255, 255, 255), sh=False, r=22)
        yy = y + pad // 2 - 4
        for ln in wrap(d, a, fs, colw - 30, 700): T(d, (M + 30, yy + fs), ln, fs, (255, 255, 255) if on else th.acc2, 700); yy += int(fs * 1.45)
        para(d, M + colw + 30, y + pad // 2 - 4, b, fs, W - 2 * M - colw - 70, (255, 255, 255) if on else th.ink, 500, 1.45)
        y += hh + 14
    if note: para(d, M, y + 8, note, 28, W - 2 * M, th.ink, 500)
    footer(d, th); c.save(o, quality=95, subsampling=0); H = 1440
def s_inci(th, P, o, rows=None, title=None, num=None, start=1, total=None, src=None):
    c, d = canvas(th); rows = rows if rows is not None else P['inci']; total = total or len(rows)
    y = header(c, d, th, 'Full ingredients', title or '全成分 · 中英对照', f"共 {total} 种 · 按包装顺序 · 中文名参照 NMPA 原料目录", num or P.get('n_inci', '08'))
    rh = min(128, (H - 96 - 90 - y) // max(len(rows), 8)); fe = 36 if rh > 100 else (30 if rh > 60 else 24)
    for i, (en, zh) in enumerate(rows):
        card(c, (M, y, W - M, y + rh - (12 if rh > 60 else 6)), sh=False, r=14)
        by = y + rh // 2 + (2 if rh > 60 else 5)
        T(d, (M + 38, by), '%02d' % (i + start), 24 if rh <= 60 else 30, th.acc, 700, fam=SERIF)
        f = cjk.font('/usr/share/fonts/opentype/inter/Inter-Medium.otf', fe); e = en
        zw = TW(d, zh, fe + 2, 700)
        fz = fe
        zs = fe + 2; av = W - 2 * M - 150 - 30
        while d.textlength(e, font=f) + TW(d, zh, zs, 700) > av and fz > 19:
            fz -= 1; zs = max(20, zs - 1); f = cjk.font('/usr/share/fonts/opentype/inter/Inter-Medium.otf', fz)
        if d.textlength(e, font=f) + TW(d, zh, zs, 700) > av:
            zs = 22
            while TW(d, zh, zs, 700) > av + 30 and zs > 16: zs -= 1
            d.text((M + 104, by - 15), e, font=f, fill=th.ink, anchor='ls'); T(d, (W - M - 22, by + 13), zh, zs, th.acc2, 700, 'r')
        else:
            d.text((M + 104, by), e, font=f, fill=th.ink, anchor='ls'); T(d, (W - M - 22, by), zh, zs, th.acc2, 700, 'r')
        y += rh
    para(d, M, y + 12, '来源：' + (src or P['inci_src']) + '；以收到的包装为准', 24, W - 2 * M, th.ink, 500)
    footer(d, th); c.save(o, quality=95, subsampling=0)
if __name__ == '__main__':
    spec = json.load(open(sys.argv[1])); th = Th(**{k: (tuple(v) if isinstance(v, list) else v) for k, v in spec['theme'].items()}); P = spec['product']; out = sys.argv[2]; CUR = th
    n = 1; s_numbers(th, P, f'{out}/资料01-数据一览.jpg')
    for g in P['ingr']: n += 1; s_ingr(th, P, g, n, f"{out}/资料{n:02d}-成分-{g['cn'].split('（')[0]}.jpg")
    for r in P['rows']:
        n += 1; s_rows(th, r['label'], r['title'], r.get('sub'), '%02d' % n, r['rows'], f"{out}/资料{n:02d}-{r['file']}.jpg", r.get('note'), r.get('hl'), r.get('colw', 300), r.get('fs', 34), r.get('img'))
    if P.get('inci_list'):
        PER = 17
        for it in P['inci_list']:
            rows = it['rows']; pages = [rows[i:i + PER] for i in range(0, len(rows), PER)]
            for pi, pg in enumerate(pages):
                LAST = (it is P['inci_list'][-1] and pi == len(pages) - 1); n += 1; tt = it['name'] + (f'（{pi + 1}/{len(pages)}）' if len(pages) > 1 else '')
                s_inci(th, P, f"{out}/资料{n:02d}-全成分-{it['file']}{'-' + str(pi + 1) if len(pages) > 1 else ''}.jpg", pg, tt, '%02d' % n, pi * PER + 1, len(rows), it['src'])
    else:
        LAST = True; n += 1; P['n_inci'] = '%02d' % n; s_inci(th, P, f'{out}/资料{n:02d}-全成分中英对照.jpg')

    if ST(th) == 'clean':
        import glob, numpy as np
        fs = sorted(glob.glob(out + '/资料*.jpg'))
        for f in fs[:-1]:
            im = Image.open(f); a = np.asarray(im).astype(int); H = im.height; blank = np.asarray(canvas(th)[0]).astype(int)
            rows = np.where(np.abs(a - blank).sum(axis=2).max(axis=1) > 60)[0]
            cut = min(H, int(rows.max()) + 70) if len(rows) else H
            if cut < H - 40: im.crop((0, 0, W, cut)).save(f, quality=95, subsampling=0)
