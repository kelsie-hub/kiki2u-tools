# Generic ChatGPT content brief from listing data (12 Dec 2026). usage: python3 gen_brief.py <listing id> <module> <brand look line> [test-module]
import sys, os, ast, json, re, importlib
SP='/tmp/claude-0/-home-user/a37f2d08-9a7d-57f5-af76-8485b00e789e/scratchpad'
lid, mod, look = sys.argv[1], sys.argv[2], sys.argv[3]
tmod = sys.argv[4] if len(sys.argv) > 4 else ''
sys.argv = ['mk_inci.py']
os.chdir(SP+'/lrp'); sys.path.insert(0, SP+'/lrp')
import mk_inci as K
mp = K.load('../iecic/IECIC_current.csv')
M = importlib.import_module(mod)
L = [x for x in M.L if x['id'] == lid][0]
D = json.load(open(SP+'/bv5/data.json')).get(lid, {})
T = {}
if tmod:
    sys.path.insert(0, SP+'/bv5'); os.chdir(SP+'/bv5')
    try: T = importlib.import_module(tmod).T
    except Exception as e: T = {}
    os.chdir(SP+'/lrp')
STOCK = re.compile(r'myAPI|库存|有货|缺货|到货|进价|RRP|官网已下架|资料来自')
def L_(v):
    if isinstance(v, str) and v[:1] in '[(':
        try: v = ast.literal_eval(v)
        except Exception: pass
    return v
def clean(t): return re.sub(r'[；;]?\s*myAPI[^；;）]*', '', re.sub(r'（[^）]*(myAPI|旧名|官网已下架)[^）]*）', '', str(t)))
o = [f"# {L['title']}（{lid}）：ChatGPT 出图稿（12 Dec 2026）", '',
     "**一句话标准 (Kelsie 12 Dec 1:52 AM): 「风格贴近官方，但比官方大牌广告感觉，但是内容全又专业」.**", '',
     f"LAYOUT = Kelsie's existing ChatGPT template (the Swisse CoQ10 set layout she likes). Look = {look}. Big-brand ad feel, refined fonts, screens vary.",
     "Use ONLY the words below. Copy the real pack photos unchanged (淘宝成品/<Brand>/<Brand>_src or the official photos); never redraw packs or add stickers.",
     "SIZES TO SCALE (12 Dec, DermaVeen check): where one product comes in several sizes (e.g. 250 mL / 500 mL / 1 L), every SKU image shows all sizes side by side scaled by volume, the chosen size bright and the others faded; line-ups never draw a 1 L as tall as a 250 mL. The SKU count written on images must equal the real number of SKUs.", '',
     '## 系列一句话 Listing line', f"- {L['title']} · {L.get('en','')}", f"- {L.get('sub','')}", f"- 规格：{L.get('sizes','')}"]
o += ['', '## 重点 Key facts'] + [f'- {a}：{clean(b)}' for a, b in (L.get('keyfacts') or []) if not STOCK.search(str(b))]
o += ['', '## 每款 Each product (one SKU image + one detail screen each)']
for s in L['skus']:
    o.append(f"### {s.get('cn','')} · {s.get('en','')}")
    o.append(f"- 规格：{s.get('size','')} · 条码 {s.get('bc','')}")
    for key, lab in [('what','是什么'),('when','什么时候'),('ing','主要成分'),('pair','搭配')]:
        if s.get(key) and not STOCK.search(str(s[key])): o.append(f'- {lab}：{clean(s[key])}')
    for key, lab in [('sell','卖点'),('who','适合'),('scenes','场景')]:
        v = L_(s.get(key))
        if v: o.append(f"- {lab}：{'；'.join(map(str, v)) if isinstance(v,(list,tuple)) else v}")
    o.append(f"- 怎么用：{s.get('howfull') or s.get('how','')}")
    if s.get('cau'): o.append(f"- 注意：{s['cau']}")
    t = T.get(s.get('k'))
    if t and t[1] and t[1][0][0] != '✓':
        o.append('- 品牌公布的测试（写「品牌公布数据，个人感受不同」）：' + '；'.join(f'{a} {b}' for a, b in t[1]))
    for q, a in (L_(s.get('faq')) or []):
        if not STOCK.search(q + a): o.append(f'- 问：{q} 答：{a}')
    if s.get('src'): o.append(f"- 资料来源：{clean(s['src'])}")
c = L.get('compare') or D.get('compare')
if D.get('compare'):
    o += ['', '## 怎么选 Comparison', '| 款 | ' + ' | '.join(D['compare']['cols']) + ' |']
    names = dict((k, n) for k, n in D['skus'])
    for k, vals in D['compare']['rows']: o.append(f'| {names.get(k,k)} | ' + ' | '.join(vals) + ' |')
if L.get('routine'):
    o += ['', '## 系列搭配 Routine and links'] + [f'- {x}' for x in L['routine']]
o += ['', '## 一天/一周怎么用 Day plan'] + [f'- {a}：{b}' for a, b in (L.get('day') or D.get('day') or [])]
o += ['', '## 研究 Research screens (general research, not this product; small type: 「研究为公开文献摘要，不是本产品的测试结果」)']
for f in (D.get('facts') or []): o.append(f'- {f[0]}：{f[1]}（来源：{f[2]}）')
o += ['', '## 常见问题 FAQ'] + [f'- {q} {a}' for q, a in (L.get('faq') or []) if not STOCK.search(q + a)]
if L.get('warn'): o += ['', '## 注意 Cautions', f"- {L['warn']}"]
o += ['', '## 全成分中英对照 Full ingredients (pack order; Chinese = NMPA list; 「中文名见包装」 where missing or banned)']
for s in L['skus']:
    v, src = K.inci_of(lid, s)
    if not v: o.append(f"### {s.get('en','')}: full list on the received pack (not published online)"); continue
    if re.search(r'[A-Z][A-Z+ ]{4,} INGREDIENTS\s*:', v): o.append(f"### {s.get('en','')}: a set; show each product's own list from its single-product entry, do not merge the lists"); continue
    if any(len(t) > 120 or re.match(r'(?i)(plant (oils|extract)|silicone emollient|emollients and)', t) or re.search(r'[A-Za-z ]{12,}:\s', t) for t in K.split_inci(v)): o.append(f"### {s.get('en','')}: full list on the received pack (the online list is garbled or is a blend description; do NOT draw an ingredient list for this one)"); continue
    o.append(f"### {s.get('en','')} (source: {clean(src)})")
    for i, t in enumerate(K.split_inci(v), 1): o.append(f'{i} {t} {K.zh(mp, t) or "（中文名见包装）"}')
o += ['', '## 卖点 TOP 3 和阅读顺序 (Kelsie 12 Dec 1:44 AM: 「我不想让任何资料丢失，一定要非常卖点突出，好理解，内容好跟进」)',
      'TOP 3 = the first three key facts above, biggest type on main image 1 and the first detail screen.',
      '读序：品牌是谁 → 这款是什么（TOP 3）→ 重点成分 → 配方逻辑 → 研究 → 怎么选/每款 SKU → 怎么用 → 系列搭配 → 全成分中英对照 → 注意 → 常见问题 → 为什么在这里买',
      'Every fact in this brief must appear on at least one screen; Claude checks this before upload.', '',
      '## 左上角 Top-left mark', 'Every image top-left: the line 「Kiki2U家｜澳洲直邮」 only (Kiki2U casing, never KIKI). NO kangaroo mark. No 「品牌 · 澳洲原装」 capsule.', '',
      '## 看得清 Legibility (「然后膨胀，内容完整，看的清清楚楚」)', 'Screens feel full and generous, no big empty areas; Chinese body text at least 30px and small print at least 22px on a 1080-wide image; no pale grey text.', '',
      '## 禁止 Never on images', '痘 痤疮 炎 湿疹 皱 纹 抗初老 抗衰 紧致 修复 改善 美白 淡化 提亮 祛斑 最 第一 唯一 完美 超 100% 临床 治疗 药 安全 有效 认证 推荐 补 每一 价格 包邮 咖啡; no disease names; no prices or discount stickers; no devices or items we do not sell.']
out = f"/mnt/project-files/chatgpt-briefs/{lid}_{L['title'].replace(' ','')}_出图稿_brief_12Dec.md"
open(out, 'w').write('\n'.join(o)); print(out)
