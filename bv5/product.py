import copy
# Per-product set in the brand's official look (10 Dec 2026): each product detailed enough to stand as its own listing.
import os, sys, re, json
from PIL import Image, ImageDraw
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S); sys.path.insert(0, os.path.join(S, '..', 'lrp')); sys.path.insert(0, os.path.join(S, '..', 'tanv4'))
import brandbuild as BB, specs, specs2, specs3, specs4, specs5, specs6, specs7, specs8, cjk
MOD = {'RoC': 'roc_listings', 'Torriden': 'td_listings', 'Biodance': 'bd_listings', 'COSRX': 'co_listings', 'Mediheal': 'mh_listings', 'medicube': 'mc_listings', 'BeautyOfJoseon': 'boj_listings', 'TheOrdinary': 't10_listings', 'BanilaCo': 'bc_listings', 'celimax': 'cx_listings', 'TONYMOLY': 'tm_listings', 'SomeByMi': 'sb_listings', 'PyunkangYul': 'pk_listings'}
from brandbuild import W, H, para, sp, ef, tile, photo, fit, prod
import research, mk_inci
MP = mk_inci.load(os.path.join(S, '..', 'iecic', 'IECIC_current.csv'))

def head(d, b, y, en, cn, size=36):
    x = b.x0(); b.en(d, (x, y), en, 16); b.h(d, (x, y + 50), cn, size); return y + 50 + int(size * .9)

def band(c, b, k, box, own=True):
    # 12 Dec: per-product banners show ONLY this product (listing photos often showed another SKU or an item not in the listing)
    x0, y0, x1, y1 = box; d = ImageDraw.Draw(c); d.rectangle(box, fill=b.bg2)
    if own:
        hh = y1 - y0 - 40; im = fit(prod(k), int(hh * 1.6), hh); c.paste(im, (x0 + (x1 - x0 - im.width) // 2, y0 + 20 + (hh - im.height) // 2))

def p_hero(b, L, s, pi):
    c = Image.new('RGB', (W, H), b.bg); d = ImageDraw.Draw(c)
    band(c, b, s['k'], (0, 0, W, 300), own=False)
    tile(c, b, s['k'], (W // 2 - 150, 230, W // 2 + 150, 560), pad=24)
    y = 620; x = b.x0()
    b.en(d, (x, y), s['en'] if len(s['en']) < 52 else s['en'][:50].rsplit(' ', 1)[0], 14); b.h(d, (x, y + 46), s['cn'], next((z for z in (34, 30, 27, 24, 22) if cjk.width(d, s['cn'], b.fam, b.wh, z) <= W - 2 * b.mx), 20)); b.t(d, (x, y + 80), s['size'] + ' · ' + s.get('when', ''), 17, b.acc)
    y = para(d, b, (x, y + 124), s['what'], 19, W - 2 * b.mx, b.ink, maxl=4)
    who = s.get('who') or s.get('job') or []; who = who if isinstance(who, list) else [who]
    xx = b.mx; y += 10
    for t in who[:3]:
        tw = cjk.width(d, t, b.fam, b.wb, 17) + 28; d.rectangle((xx, y, xx + tw, y + 38), outline=b.ink); cjk.text(d, (xx + 14, y + 26), t, b.fam, b.wb, 17, b.ink, 'l'); xx += tw + 10
    b.foot(d); return c

def p_test(b, L, s, pi):
    c = Image.new('RGB', (W, H), b.bg); d = ImageDraw.Draw(c); band(c, b, s['k'], (0, 0, W, 230))
    y = head(d, b, 286, 'BRAND TEST RESULTS', pi['test_t'])
    b.t(d, (b.x0(), y + 4), '品牌官网公布的测试结果，是使用感受，个人感受会不同', 15, b.acc); y += 40
    for big, t in pi['test']:
        d.line((48, y, W - 48, y), fill=b.line); y += 58
        (cjk.text(d, (48, y), big, b.fam, 300, 36, b.ink, 'l') if re.search(r'[\u4e00-\u9fff]', big) else sp(d, (48, y), big, ef('sansl', 42), b.ink)); para(d, b, (210, y - 24), t, 19, W - 260, b.ink, maxl=2); y += 22
    y += 12; d.line((48, y, W - 48, y), fill=b.line); y += 40
    b.t(d, (48, y), '官网还写了', 19, b.ink, w=500); y += 36
    for t in pi['also']:
        d.ellipse((50, y - 13, 58, y - 5), fill=b.acc); y = para(d, b, (72, y), t, 17, W - 120, b.ink, maxl=2, lh=1.45) + 4
    cjk.text(d, (48, H - 62), '来源：' + pi.get('src', specs.R), b.fam, b.wb, 13, b.acc, 'l'); b.foot(d); return c

def p_logic(b, L, s, pi):
    c = Image.new('RGB', (W, H), b.bg2); d = ImageDraw.Draw(c)
    y = head(d, b, 90, 'THE FORMULA', '配方逻辑：为什么这几样放在一起')
    y = para(d, b, (48, y + 20), pi['logic'], 19, W - 96, b.ink, maxl=5) + 10
    for name, job in pi['roles']:
        d.rectangle((48, y, W - 48, y + 112), fill=(255, 255, 255), outline=b.line); d.line((48, y, 92, y), fill=b.ink, width=3)
        cjk.text(d, (72, y + 44), name, b.fam, 500, 22, b.ink, 'l'); para(d, b, (72, y + 80), job, 17, W - 160, b.acc, maxl=2, lh=1.4); y += 128
    b.foot(d); return c

def p_ingr(b, L, s, r, img, pi):
    key, rx, cn, en, icon, what, study, src = r
    c = Image.new('RGB', (W, H), b.bg); d = ImageDraw.Draw(c); band(c, b, s['k'], (0, 0, W, 300))
    y = head(d, b, 360, 'KEY INGREDIENT · ' + en.upper()[:30], cn, 36)
    d.line((48, y + 10, W - 48, y + 10), fill=b.line); y += 52
    b.t(d, (48, y), '它做什么', 20, b.ink, w=500); y = para(d, b, (48, y + 36), what, 18, W - 96, b.ink, maxl=5, lh=1.5) + 14
    d.line((48, y, W - 48, y), fill=b.line); y += 40
    b.t(d, (48, y), '研究怎么说', 20, b.ink, w=500); y = para(d, b, (48, y + 36), study, 18, W - 96, b.ink, maxl=7, lh=1.5) + 8
    y = para(d, b, (48, y + 6), '来源：' + src, 14, W - 96, b.acc, maxl=2) + 24
    role = next((j for n, j in pi['roles'] if cn.split('（')[0][:3] in n or en.split(' ')[0].lower() in n.lower()), None)
    if role and y < H - 200:
        d.rectangle((48, y, W - 48, y + 150), fill=b.bg2); tile(c, b, s['k'], (60, y + 12, 186, y + 138), pad=8); d = ImageDraw.Draw(c)
        b.t(d, (210, y + 52), '在这款里', 19, b.ink, w=500); para(d, b, (210, y + 88), role, 17, W - 280, b.ink, maxl=2)
    cjk.text(d, (48, H - 62), '研究为公开文献摘要，不是本产品的测试结果', b.fam, b.wb, 14, b.acc, 'l'); b.foot(d); return c

def brandbuild_wrap(d, b, t, sz, mw):
    return BB.wrap(d, t, b.fam, b.wb, sz, mw)

def p_how(b, L, s, pi):
    c = Image.new('RGB', (W, H), b.bg); d = ImageDraw.Draw(c)
    steps = [t.strip() for t in re.split(r'\d\.\s*', s['howfull']) if t.strip()]
    # long steps used to be cut at 2 lines: split them on ；so every word shows
    out = []
    for t in steps:
        if len(brandbuild_wrap(d, b, t, 18, W - 160)) > 2: out += [u.strip() for u in re.split(r'[；;]', t) if u.strip()]
        else: out.append(t)
    steps = out
    cl = len(brandbuild_wrap(d, b, s['cau'], 16, W - 136)); boxh = max(150, 72 + cl * 24 + 18)
    for sz, gap in ((18, 50), (18, 36), (17, 30), (16, 26)):
        lh = int(sz * 1.45); need = sum(gap + max(30, len(brandbuild_wrap(d, b, t, sz, W - 160)) * lh) for t in steps)
        ph = min(330, H - 60 - 16 - boxh - 142 - need)
        if ph >= 150: break
    if ph >= 150: band(c, b, s['k'], (0, 0, W, ph)); y = head(d, b, ph + 60, 'HOW TO USE', '这样用')
    else: y = head(d, b, 70, 'HOW TO USE', '这样用')
    for i, t in enumerate(steps):
        d.line((48, y + 10, W - 48, y + 10), fill=b.line); y += gap
        sp(d, (48, y + 4), f'{i+1:02d}', ef('sansl', 28 if sz == 18 else 24), b.acc); y = max(y + 30, para(d, b, (110, y), t, sz, W - 160, b.ink, maxl=9, lh=1.45))
    y += 16; d.rectangle((48, y, W - 48, y + boxh), fill=b.bg2); b.t(d, (68, y + 38), '注意', 19, b.ink, w=500)
    para(d, b, (68, y + 72), s['cau'], 16, W - 136, b.ink, maxl=12, lh=1.5); b.foot(d); return c

def p_inci(b, L, s):
    toks = mk_inci.split_inci(s['inci']); per = 13; pages = []
    for pg in range(0, max(len(toks), 1), per):
        c = Image.new('RGB', (W, H), b.bg); d = ImageDraw.Draw(c)
        n = (len(toks) + per - 1) // per
        y = head(d, b, 80, 'FULL INGREDIENTS', '全成分 · 中英对照' + (f'（{pg // per + 1}/{n}）' if n > 1 else ''), 34)
        b.t(d, (b.x0(), y + 6), '按包装顺序 · 中文名参照 NMPA《已使用化妆品原料目录》· 以收到的包装为准', 14, b.acc); y += 44
        for i, t in enumerate(toks[pg:pg + per]):
            lab = t.startswith('[') and t.endswith(']')
            zhn = '套装里这一款的成分' if lab else (mk_inci.zh(MP, t) or '（中文名见包装）')
            t = t.strip('[]') if lab else t
            if i % 2 == 0: d.rectangle((40, y, W - 40, y + 56), fill=b.bg2)
            sp(d, (56, y + 34), f'{pg + i + 1:02d}', ef('sansl', 16), b.acc)
            d.text((100, y + 24), t[:58], font=ef('sans', 16), fill=b.ink, anchor='ls')
            cjk.text(d, (100, y + 47), zhn[:30], b.fam, b.wb, 16, b.acc, 'l'); y += 56
        b.foot(d); pages.append(c)
    return pages

def p_faq(b, L, s, pi):
    c = Image.new('RGB', (W, H), b.bg2); d = ImageDraw.Draw(c)
    y = head(d, b, 90, 'GOOD TO KNOW', '常见问题和搭配')
    for q, a in [qa for qa in (s.get('faq') or []) + pi.get('faq_more', []) if not re.search('有货|myAPI|到货', qa[0] + qa[1])]:
        d.line((48, y + 10, W - 48, y + 10), fill=b.line); y += 52
        b.t(d, (48, y), 'Q  ' + q, 20, b.ink, w=500); y = para(d, b, (48, y + 36), 'A  ' + a, 18, W - 96, b.ink, maxl=3) + 6
    if s.get('pair'):
        y += 20; d.rectangle((48, y, W - 48, y + 120), fill=(255, 255, 255), outline=b.line)
        b.t(d, (68, y + 40), '搭配', 19, b.ink, w=500); para(d, b, (68, y + 76), s.get('pair', ''), 17, W - 136, b.ink, maxl=2)
    b.foot(d); return c

def stars(d, x, y, n, col, r=11):
    import math
    for i in range(5):
        cx = x + i * (2 * r + 6) + r; pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * .45; pts.append((cx + rr * math.cos(a), y + rr * math.sin(a)))
        d.polygon(pts, fill=col if i < round(n) else None, outline=col)

def p_review(b, L, s, pi):
    rv = pi['reviews']; c = Image.new('RGB', (W, H), b.bg); d = ImageDraw.Draw(c)
    y = head(d, b, 90, 'REAL REVIEWS', '买过的人怎么说')
    if b.al == 'm': b = copy.copy(b); b.al = 'l'
    y += 30; d.rectangle((48, y, W - 48, y + 130), fill=b.bg2)
    sp(d, (80, y + 92), f"{rv['avg']}", ef('sansl', 64), b.ink); sp(d, (80 + d.textlength(str(rv['avg']), font=ef('sansl', 64)) + 8, y + 92), '/ 5', ef('sansl', 26), b.acc)
    xr = max(300, int(80 + d.textlength(str(rv['avg']), font=ef('sansl', 64)) + 8 + d.textlength('/ 5', font=ef('sansl', 26)) + 40))
    stars(d, xr, y + 48, rv['avg'], b.ink); b.t(d, (xr, y + 96), rv['count'], 17, b.ink)
    y += 160
    for q in rv['quotes'][:3]:
        d.line((48, y, W - 48, y), fill=b.line); y += 36
        if q.get('star'): stars(d, 60, y - 6, q['star'], b.acc, r=8)
        cjk.text(d, (190 if q.get('star') else 48, y), q['who'], b.fam, b.wb, 14, b.acc, 'l'); y += 34
        y = para(d, b, (48, y), '“' + q['cn'] + '”', 20, W - 96, b.ink, maxl=3, lh=1.45) + 2
        f = ef('serifi' if b.enf == 'serifi' else 'sansl', 15); ln = ''
        for w_ in q['en'].split():
            if d.textlength(ln + ' ' + w_, font=f) > W - 96: d.text((48, y + 4), ln.strip(), font=f, fill=b.acc, anchor='ls'); y += 22; ln = ''
            ln += ' ' + w_
        d.text((48, y + 4), ln.strip(), font=f, fill=b.acc, anchor='ls'); y += 30
    para(d, b, (48, H - 96), '来源：' + rv['src'] + '。原文摘录，中文为翻译；个人感受会不同。', 13, W - 96, b.acc, maxl=2)
    b.foot(d); return c

def _cl(t):
    t = re.sub(r'[（(][^（）()]*(myAPI|官网已下架|官网没有|资料来自|旧名)[^（）()]*[）)]', '', t)
    t = re.sub(r'[^。；]*(缺货|到货|有货|下架|库存)[^。；]*[。；]?', '', t)
    t = t.replace('红肿', '发红'); t = re.sub(r'（myAPI[^）]*）', '', t); t = re.sub(r'(7 Dec )?myAPI( 7 Dec)? ?', '澳洲供应商资料', t)
    return t.strip()
def clean_sku(s):
    from en_clean import clean_en  # 11 Dec: no claim words in English names on images
    s['en'] = clean_en(s.get('en', '')); s['cn'] = clean_en(s.get('cn', ''))
    # internal stock / supplier wording never goes on customer screens
    for k in ('what', 'size', 'cau', 'how', 'howfull', 'pair', 'job', 'who'):
        if isinstance(s.get(k), str): s[k] = _cl(s[k])
    s['faq'] = [(q, _cl(a)) for q, a in (s.get('faq') or []) if not re.search('有货|到货|下架|缺货', q + a) and _cl(a)]
    return s

def build(lid, k, pi, out):
    L = next(x for x in specs.SP + specs2.SP + specs3.SP + specs4.SP + specs5.SP + specs6.SP + specs7.SP + specs8.SP if x['id'] == lid); b = BB.STY[L['brand']]
    R = __import__('listings' if lid in ('medicube1', 'cica1') else (BB.DATA.get(lid, {}).get('mod') or MOD[L['brand']]))
    LL = [v for kk, v in vars(R).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]][0]
    s = dict(next(x for x in next(l for l in LL if l['id'] == lid)['skus'] if x['k'] == k))
    if not s.get('inci') or len(str(s.get('inci'))) < 20: s['inci'] = mk_inci.inci_of(lid, s)[0] or ''
    s = clean_sku(s)
    if not s.get('howfull'): s['howfull'] = s.get('how', '')
    if not s.get('cau'): s['cau'] = (BB.DATA.get(lid, {}).get('warn') or '仅限外用；先在小块皮肤试用；避开眼睛；用后不适请停用').replace('；', '。', 1)
    if not s.get('who'): s['who'] = s.get('job') or []
    if b.al == 'm':  # centred brands (BoJ): body text on product screens is left-aligned
        import copy; b = copy.copy(b); b.al = 'l'
    os.makedirs(out, exist_ok=True); sc = [('单品01-是什么', p_hero(b, L, s, pi)), ('单品02-官网测试', p_test(b, L, s, pi)), ('单品03-配方逻辑', p_logic(b, L, s, pi))]
    items = [{'cn': x, 'en': ''} for x in re.split('[、，,]', s['ing'])] + [{'cn': '', 'en': t} for t in mk_inci.split_inci(s['inci'])]
    got = []
    for it in items:
        t = it['cn'] or it['en']
        for r in research.R:
            if r[0] in [g[0] for g in got]: continue
            if (it['cn'] and re.search(r[1], t, re.I)) or (it['en'] and re.search(r'(?i)(?<![a-z])(?:' + r[1] + r')(?![a-z])', t)): got.append(r)
    for j, r in enumerate(got[:4]): sc.append((f'单品0{4+j}-成分-{r[2].split("（")[0]}', p_ingr(b, L, s, r, pi['ingimg'][j % len(pi['ingimg'])], pi)))
    n = len(sc) + 1; sc.append((f'单品{n:02d}-怎么用', p_how(b, L, s, pi))); [sc.append((f'单品{n+1:02d}-全成分中英对照' + (f'-{i+1}' if len(pp) > 1 else ''), im)) for pp in [p_inci(b, L, s) if mk_inci.split_inci(s.get('inci') or '') else []] for i, im in enumerate(pp)]; sc.append((f'单品{n+2:02d}-常见问题', p_faq(b, L, s, pi)))
    if pi.get('reviews'): sc.append((f'单品{n+3:02d}-买家评价', p_review(b, L, s, pi)))
    for nm, im in sc: im.save(os.path.join(out, nm + '.jpg'), quality=92)
    cs = Image.new('RGB', (6 * 240, 2 * 320), 'white')
    for i, (nm, im) in enumerate(sc): t = im.copy(); t.thumbnail((240, 320)); cs.paste(t, ((i % 6) * 240, (i // 6) * 320))
    cs.save(out + '_cs.jpg', quality=85); return [nm for nm, _ in sc]

if __name__ == '__main__':
    PI = dict(img=('RoC_12_model_retinol_capsules.jpg', (0, 0, 1, .52), .5), tex=('RoC_17_texture_hydration_capsules.jpg', (.2, .38, 1, .88), .5),
              how=('RoC_13_model_derm_correxion_eye_repair.jpg', (0, 0, 1, .42), .5), ingimg=[('RoC_05_brand_texture_background.jpg', None, .5), ('RoC_09_texture_deep_wrinkle_serum.jpg', (0, .5, 1, 1), .5)],
              test_t='用 1 晚，97% 觉得更顺滑',
              test=[('97%', '用 1 晚，觉得皮肤更顺滑'), ('63%', '用 1 周，皮肤水分多 63%'), ('3/4', '用 4 周，纹路看起来少了，4 个人里 3 个说比预期好'), ('0', '测试里全部受试者没有刺激感')],
              also=['胶囊是植物来源、可生物降解，单颗密封，视黄醇保持新鲜', '一颗够涂脸、脖子和前胸', '无香精、皮肤科测试、PETA 认可不做动物测试'],
              logic='视黄醇管纹路和肤质；神经酰胺帮皮肤屏障留住水分，让初次用视黄醇少一点干燥感；维生素E类成分和大豆油让质地丝滑。单颗密封的胶囊让视黄醇不接触空气，开一颗用一颗。',
              roles=[('视黄醇 Retinol', '夜间用，让纹路和肤质看起来更平滑'), ('神经酰胺 NP', '屏障里本来就有的脂质，帮皮肤留住水分'), ('二甲基甲氧基苯并二氢吡喃醇', '维生素E类成分，和视黄醇一起放在配方里'), ('单颗密封胶囊', '不接触空气，每次用量一样')],
              reviews=dict(avg=4.5, count='137 条评价 · 美国 Ulta Beauty（同款胶囊）', src='ulta.com RoC Retinol Correxion Line Smoothing Night Serum Capsules 商品页，10 Dec 2026 查看',
                           quotes=[dict(star=5, who='Suz', cn='我住的地方气候很干。不是每晚用，一周 3–4 次，差别很明显。', en="Live in a very dry climate. Don't use it every night but 3-4 times a week. Makes a huge difference."),
                                   dict(star=5, who='nic3896', cn='用完第二天早上，脸看起来总是更顺滑。', en='face always looks smoother the morning after'),
                                   dict(star=5, who='Lisa', cn='刚开始用，很喜欢用完皮肤软软的感觉。', en='I just started using this, but I love how soft my skin feels so soft.')]),
              faq_more=[('初次用视黄醇怎么开始？', '隔天晚上用一颗，两周后皮肤适应了再每晚用；白天每天涂防晒。'), ('可以和别的视黄醇一起用吗？', '一次只加一款视黄醇产品，别叠用。')])
    print(build('roc01', 'roc169852', PI, os.path.join(S, 'out_prod', 'roc01_169852')))
