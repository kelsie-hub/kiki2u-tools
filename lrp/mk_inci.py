# 全成分中英对照 image + md per SKU, add-only. 8 Dec 2026.
# usage: python3 mk_inci.py IECIC_current.csv [id prefixes]  -> out_inci/<id>/全成分NN-<sku>.jpg + <file>_全成分中英对照.md
import os, sys, re, csv, json
import mk_ingr as M
from inci_fill import FILL
from PIL import Image
B0 = M.B0; W, H = M.W, M.H
Canvas, F, NAVY, BLUE, GREY, WHITE = M.Canvas, M.F, M.NAVY, M.BLUE, M.GREY, M.WHITE
NOTE = '按包装顺序 · 中文名参照 NMPA《已使用化妆品原料目录》2025 · 以收到的包装为准'
TXT = []; MISS = {}; SAFE = {}
_P = open(os.path.join(B0, '..', 'oral7', 'scan.sh'), encoding='utf-8').read().split("PAT='")[1].split("'")[0]
BAN = re.compile(_P + '|药|大麻|皱', re.I)

def norm(s):
    s = s.lower().replace('（', '(').replace('）', ')')
    s = re.sub(r'[\*\#\^†‡]+', '', s)
    s = re.sub(r'\s+', ' ', s).strip(' .;')
    return s

def load(path):
    # 11 Dec fix: whole INCI names first, then parts of mixtures only where no own entry exists
    # (before, "Niacinamide" took the name of the earlier "Biotin/Folic Acid/.../Niacinamide" mixture row).
    mp = {}
    rows = list(csv.reader(open(path, encoding='utf-8-sig')))
    hdr = rows[0]
    ci = next(i for i, h in enumerate(hdr) if '中文' in h); ei = next(i for i, h in enumerate(hdr) if 'INCI' in h.upper() or '英文' in h)
    pairs = [(r[ci].strip(), r[ei].strip()) for r in rows[1:] if len(r) > max(ci, ei) and r[ci].strip() and r[ei].strip()]
    for cn, en in pairs:
        k = norm(en)
        if k not in mp: mp[k] = cn
    for cn, en in pairs:
        for e in re.split(r'[;；/]| or ', en):
            k = norm(e)
            if k and k not in mp: mp[k] = cn
    for k in list(mp):
        k2 = re.sub(r'\s*\(.*?\)', '', k).strip()
        if k2 and k2 not in mp: mp[k2] = mp[k]
    for k in list(mp):
        k3 = re.sub(r'[\s\-]', '', k)
        if k3 not in mp: mp[k3] = mp[k]
    mp['butyrospermumparkii(sheabutter)'] = mp.get('butyrospermum parkii (shea) butter', '')
    return mp

ALIAS = {'water': 'aqua', 'aqua/water': 'aqua', 'aqua / water / eau': 'aqua', 'aqua (water)': 'aqua', 'water(aqua)': 'aqua', 'water (aqua)': 'aqua',
         'fragrance': 'parfum', 'parfum (fragrance)': 'parfum', 'fragrance (parfum)': 'parfum', 'perfume': 'parfum'}
BRIT = [('hydrolysed', 'hydrolyzed'), ('glycerine', 'glycerin'), ('purified water', 'aqua'), ('ceramide 3', 'ceramide np'), ('sodium carboxy methyl cellulose', 'cellulose gum')]
def zh(mp, t):
    r = zh0(mp, t)
    if r and BAN.search(r): SAFE[r] = SAFE.get(r, 0) + 1; return ''
    return r
def zh0(mp, t):
    r = _zh(mp, t)
    if r: return r
    parts = [x for x in re.split(r'\s*/\s*', t) if x.strip()]
    if len(parts) > 1:
        for x in parts:
            r = _zh(mp, x, False)
            if r: MISS.pop(t, None); return r
    return ''
def _zh(mp, t, count=True):
    from inci_tokfix import ALIAS2
    t = ALIAS2.get(t.strip().lower(), t)
    t = re.sub(r'(?i)^(active|actives)\s*[:：]\s*', '', t)
    t = re.sub(r'\(\s*[\d.]+\s*%\s*\)|^\s*100%\s*', '', t)
    k = norm(t)
    for a, b in BRIT: k = k.replace(a, b)
    if '/' in k and all(norm(x) in ('aqua', 'water', 'eau', 'aqua (water', 'eau)') or norm(x) in ALIAS for x in k.split('/')): k = 'aqua'
    for cand in [k, re.sub(r'[\s\-]', '', k), ALIAS.get(k, ''), re.sub(r'\s*\(.*?\)', '', k), re.sub(r'.*\((.*)\).*', r'\1', k)]:
        if cand and cand in mp: return mp[cand]
    if k.startswith('ci ') and k.replace(' ', '') in {x.replace(' ', '') for x in mp}:
        for x in mp:
            if x.replace(' ', '') == k.replace(' ', ''): return mp[x]
    if count: MISS[t] = MISS.get(t, 0) + 1
    return ''

NOTE_W = r'(?i)official|myapi|\bsite\b|typo|barcode|retailer|translated|source|\bCW\b|check|pack\b|label|matches|differs|version|supplier|ARTG|not found|wrong|garbled|spelling|corrected|identical|see each|read from|\bpage\b|\bnot in\b'
def clean_notes(s):
    # research notes were stored inside some INCI strings (official/myAPI/barcode remarks): keep only the ingredient list
    if re.match(r'(?i)\s*(official:\s*not published|see components|not found|n/?a\b|成分表待核对)', s): return ''
    s = s.split('||')[0]
    s = re.sub(r'\bVit\.\s*', 'Vitamin ', s)
    s = re.sub(r'(?i)^\s*partial\s*(\([^)]*\))?\s*:\s*', '', s)
    s = re.sub(r'(?i)^\s*does not include\s+(?:(?:mineral oil|perfume|free of ethyl alcohol|parabens?|alcohol|silicones?|colou?rants?)[ ,/]*)+', '', s)
    s = re.sub(r'(?i)^\s*kit-specific[^.]*?\)\.\s*', '', s)
    s = re.sub(r'(?i)^\s*(two official versions exist[^:]*:)?\s*', '', s)
    s = re.sub(r'(?i)^\s*(actives )?only on official site\s*:\s*', '', s)
    s = re.sub(r'(?i)^\s*(official|site)\s*(\([^)]*\))?[^:：,]{0,40}[:：]\s*', '', s)
    s = re.sub(r'\[[^\]]*\]', lambda m: m.group(0) if not re.search(NOTE_W, m.group(0)) else '', s)
    s = re.sub(r'\((?:[^()]|\([^()]*\))*\)', lambda m: m.group(0) if not re.search(NOTE_W, m.group(0)) else '', s)
    s = re.split(r'(?i)\.\s*(?:NOTE|Matches|myAPI|KR NEW|Same as|AU official|US \(|->)', s)[0]
    s = re.split(r'\s*->', s)[0]
    s = re.sub(r'\s*\|\s*(?:US|KR|AU)\b.*$', '', s)
    s = re.sub(r'\s*\|\s*([^:|]{3,60}):\s*', r', [\1], ', s)
    s = re.sub(r'\b(TONER|AMPOULE|SERUM|CREAM|ESSENCE|CLEANSER)\s*[:：]\s*', r', [\1], ', s)
    return s.strip().rstrip('.').strip(', ')
def keep_token(t):
    return bool(t.strip()) and not re.search(r'(?i)not found|see each item|identical to|matches myapi|check the|myapi|official', t)
def split_inci(s):
    from inci_tokfix import fix_raw
    s = fix_raw(clean_notes(s))
    s = re.sub(r'(?i)^\s*(ingredients?|inci)\s*[:：]\s*', '', s)
    s = re.sub(r'(?i)\s+(active|other|inactive) ingredients?\s*[:：]?\s+', ', ', s)
    s = re.sub(r'(?i)\(?\s*f\.i\.l\..*?\)?$', '', s)
    s = re.split(r'(?i)\bmay contain\b|\[\+/-\]|\+/-', s)[0]
    out, d, cur = [], 0, ''
    for j, ch in enumerate(s):
        nxt = s[j + 1] if j + 1 < len(s) else ''
        if ch in '([': d += 1
        if ch in ')]': d -= 1
        if ch in ',，;；' and d <= 0 and not (cur[-1:].isdigit() and nxt.isdigit()): out.append(cur); cur = ''
        else: cur += ch
    out.append(cur)
    toks = [re.sub(r'^\s*100%\s*', '', re.split(r'\.\s+(?=[\d\*A-Z])', t.strip())[0]).strip(' .\n†*') for t in out if t.strip(' .\n')]
    toks = [t for t in toks if not re.match(r'(?i)n/?a\b', t)]
    def cl(t):
        t = re.sub(r'(?i)^(active|other|inactive) ingredients?\s*[:：]?\s*', '', t)
        t = re.sub(r'(?i)^each\s*[\d.]+\s*(g|ml|mL)\s*contains\s*[:：]?\s*', '', t)
        t = re.sub(r'[…\.]{3,}', ' ', t)
        t = re.sub(r'(?i)\s+[\d.]+\s*(%\s*(w/w|w/v)?|mg|g)\b.*$', '', t)
        return t.strip()
    toks = [cl(t) for t in toks]
    toks = [t for t in toks if t]
    return [t for t in toks if t and keep_token(t) and not re.search(r'[\u4e00-\u9fff]', t)]

def inci_of(lid, s):
    for (l, pre), (v, src) in FILL.items():
        if l == lid and str(s.get('en', '')).startswith(pre): return v, src
    v = str(s.get('inci') or '')
    if len(v) < 20 or 'not found' in v.lower(): return '', ''
    return v, s.get('inci_src', '官网 / 包装')

def screens(L, s, rows, src, out, n0):
    names = []; per = 23
    chunks = [rows[i:i + per * 2] for i in range(0, len(rows), per * 2)]
    for ci, ch in enumerate(chunks):
        c = Canvas(W, H)
        c.header('全成分 · 中英对照', L['title'], y=58, size=54)
        c.rect((40, 205, 1040, 315), r=24, fill=WHITE)
        from en_clean import clean_en; cnd = clean_en(s['cn']); nf = F('Black', 36 if c.tw(cnd, F('Black', 36)) < 900 else 28)
        c.text((70, 243), cnd + (f'（{ci + 1}/{len(chunks)}）' if len(chunks) > 1 else ''), nf, NAVY, anchor='lm'); TXT.append(cnd)
        from en_clean import clean_en; c.text((70, 290), clean_en(s.get('en', ''))[:70], F('Regular', 22), GREY, anchor='lm')
        c.rect((40, 330, 1040, 1385), r=24, fill=WHITE)
        cols = [ch[:per], ch[per:]] if len(ch) > per else [ch]
        cw = 1000 / len(cols)
        lh = 44
        for k, col in enumerate(cols):
            x = 60 + k * cw; y = 348
            for (i, en, cn) in col:
                c.text((x, y), f'{i}.', F('Bold', 18), BLUE, anchor='la')
                cnt = cn or '（中文名见包装）'
                c.text((x + 40, y), cnt, F('Bold', 20) if cn else F('Regular', 16), NAVY if cn else GREY, anchor='la'); TXT.append(cnt)
                ef = F('Regular', 15); e = en
                while c.tw(e, ef) > cw - 60 and len(e) > 8: e = e[:-2]
                if e != en: e = e.rstrip() + '…'
                c.text((x + 40, y + 21), e, ef, GREY, anchor='la')
                y += lh * (1.0 if len(cols) > 1 else 1.0)
        c.text((W / 2, 1362), '全成分来源：' + src[:60], F('Regular', 17), GREY, anchor='mm'); c.foot(NOTE)
        nm = f'全成分{n0 + ci:02d}-{re.sub(r"[ /／]", "", s["cn"])}.jpg'
        c.im.resize((W, H), Image.LANCZOS).save(os.path.join(out, nm), quality=92); names.append(nm)
    return names

def run(path, want):
    mp = load(path); print('map', len(mp))
    got = M.find_listings(); done = 0
    for lid in sorted(got):
        if want and not any(lid.startswith(w) for w in want): continue
        m, L = got[lid]; out = os.path.join(B0, 'out_inci', lid); md = [f'# {L["title"]} · 全成分中英对照', '', '店铺：Kiki2U家｜澳洲直邮　|　8 Dec 2026 加（只加不换）', '', NOTE, '']
        n = 1; any_ = False
        for s in L['skus']:
            v, src = inci_of(lid, s)
            if not v: continue
            toks = split_inci(v); rows = [(i + 1, t, zh(mp, t)) for i, t in enumerate(toks)]
            os.makedirs(out, exist_ok=True); any_ = True
            nm = screens(L, s, rows, src, out, n); n += len(nm)
            md += [f'## {s["cn"]}（{s.get("en", "")}）', '', f'来源：{src}', '', '| # | 中文 | English (INCI) |', '|---|---|---|'] + [f'| {i} | {cn or "（中文名见包装）"} | {en} |' for i, en, cn in rows] + ['', '图：' + '、'.join(nm), '']
        if any_:
            open(os.path.join(out, f'{L["file"]}_全成分中英对照.md'), 'w', encoding='utf-8').write('\n'.join(md)); TXT.append('\n'.join(md)); done += 1
    open(os.path.join(B0, 'out_inci', 'all_text.txt'), 'a', encoding='utf-8').write('\n'.join(TXT) + '\n')
    json.dump(sorted(MISS.items(), key=lambda x: -x[1]), open(os.path.join(B0, 'out_inci', 'missing.json'), 'w'), ensure_ascii=False, indent=0)
    json.dump(sorted(SAFE.items(), key=lambda x: -x[1]), open(os.path.join(B0, 'out_inci', 'english_only_banned.json'), 'w'), ensure_ascii=False, indent=0)
    print('english-only (banned char in official name)', len(SAFE), sum(SAFE.values()))
    print('listings', done, 'missing tokens', len(MISS), sum(MISS.values()))

if __name__ == '__main__':
    os.makedirs(os.path.join(B0, 'out_inci'), exist_ok=True)
    run(sys.argv[1], sys.argv[2:])
