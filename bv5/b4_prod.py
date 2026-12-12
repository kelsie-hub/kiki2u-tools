# Per-product sets for NIVEA, Neutrogena, QV, Weleda, La Roche-Posay cica1 (10 Dec 2026).
# Test lines are pulled from each pack info.txt Claims with a whitelist: only moisture hours, user-feel % (hydrated/smooth/soft/comfortable/clean),
# cleansing numbers and test labels. Wrinkle, firming, spot, pore, acne, brightening and sweat claims are never used.
import os, sys, re, glob
IDS = [a for a in sys.argv[1:] if not a.endswith('.py')]; sys.argv = sys.argv[:1]
import product as P, specs4, research
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PACKS = [os.path.join(B, 'ng_pack', 'Neutrogena_src'), os.path.join(B, 'nv_pack', 'NIVEA_src'), os.path.join(B, 'qvpack', 'EgoQV_src'), os.path.join(B, 'wl_pack', 'Weleda_src'), os.path.join(B, 'devpack')]
SRC = {'NIVEA': 'nivea.com.au 官网产品页（品牌公布的说法）', 'Neutrogena': 'neutrogena.com.au / neutrogena.com 产品页（品牌公布的说法）', 'QV': 'qvskincare.com.au 官网产品页',
       'Weleda': 'weleda.com.au 官网产品页', 'LaRochePosay': 'laroche-posay.com.au 官网产品页'}
NO = [('✓', '官网没有公布测试数字')]
FEEL = {'hydrated': '水润', 'moisturised': '水润', 'moisturized': '水润', 'smooth': '更平滑', 'smoother': '更平滑', 'soft': '更柔软', 'softer': '更柔软', 'comfortable': '舒服', 'cleaner': '更干净', 'refreshed': '清爽'}
BAD = re.compile(r'wrinkle|firm|spot|pore|acne|blemish|breakout|bright|radiant|elastic|sweat|perspir|odou?r|dark|tone|clear|plump|glow|ageing|aging|itch|irritat|sensitiv', re.I)
def claims(pde):
    for p in PACKS:
        for f in glob.glob(os.path.join(p, '**', pde, 'info.txt'), recursive=True) + [os.path.join(p, pde, 'info.txt')]:
            if os.path.exists(f):
                return ' '.join(l[7:] for l in open(f, errors='ignore').read().split('\n') if l.lower().startswith('claims'))
    return ''
def extract(c):
    tests, also, seen = [], [], set()
    for part in re.split(r'[|;]|\. ', c):
        if 'anti-perspirant' in part.lower() or 'antiperspirant' in part.lower(): continue
        m = re.search(r'(\d+)\s*(?:h|hr|hrs|hour|hours)\b[^|.]{0,25}?(moistur|hydrat|nourish)', part, re.I) or re.search(r'(moistur|hydrat|nourish)\w*[^|.]{0,30}?(\d+)\s*(?:h|hr|hrs|hours?)\b', part, re.I)
        if m:
            n = m.group(1) if m.group(1).isdigit() else m.group(2)
            if n not in seen and int(n) <= 96: tests.append((f'{n}h', f'官网：{n} 小时保湿')); seen.add(n)
        for m in re.finditer(r'(\d{2,3})%\s*(?:agreed?\s*)?(?:skin\s*)?(?:felt\s*|feels?\s*)?(?:more\s*)?(hydrated|moisturi[sz]ed|smoother|smooth|softer|soft|comfortable|cleaner|refreshed)\b', part, re.I):
            w = FEEL[m.group(2).lower()]; key = 'f' + w
            if key not in seen and int(m.group(1)) < 100: tests.append((m.group(1) + '%', f'{m.group(1)}% 的人觉得皮肤{w}（用户自评）')); seen.add(key)
        if re.search(r'removes? 99% of dirt', part, re.I) and 'd99' not in seen: tests.append(('99%', '官网：洗掉 99% 的脏东西和杂质')); seen.add('d99')
        if re.search(r'retain(?:s|ing)? 99% of skin', part, re.I) and 'r99' not in seen: tests.append(('99%', '官网：洗完保留 99% 的皮肤水分')); seen.add('r99')
        if re.search(r'5x more hydration', part, re.I) and '5x' not in seen: tests.append(('5x', '官网：水润度是不涂的 5 倍（和不涂对比）')); seen.add('5x')
        m = re.search(r'(?:consumer|clinical) study with (\d+) women', part, re.I)
        if m and 'panel' not in seen: also.append(f'{m.group(1)} 位女士参加的测试'); seen.add('panel')
    low = c.lower()
    for pat, t in [(r'dermatologic\w* (?:tested|approved|proven)|skin (?:compatibility|tolerance) dermatologic', '皮肤科测试过'), (r'ophthalmolog', '眼部也测过'), (r'no ethyl alcohol|0% alcohol|alcohol[- ]free', '不含酒精'),
                   (r'ph[- ](?:skin )?(?:neutral|balanced)', 'pH 平衡'), (r'fragrance[- ]free|perfume[- ]free|no perfume|fragrance and colou?r free|free from fragrance', '无香精'), (r'soap[- ]free', '无皂基'),
                   (r'waterproof make-?up', '能卸防水妆'), (r'\bvegan\b', '纯素配方')]:
        if re.search(pat, low) and t not in also: also.append(t)
    tests = [t for t in tests if not BAD.search(t[1])][:4]
    return tests, also[:3]
done = []; ids = IDS; log = []
for L in specs4.SP:
    if ids and L['id'] not in ids: continue
    R = __import__(P.BB.DATA[L['id']]['mod']); LL = [v for kk, v in vars(R).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]]
    Lx = next(l for LLi in LL for l in LLi if l['id'] == L['id'])
    for s in Lx['skus']:
        pde = re.sub(r'^[a-z]+', '', s['k']) or s['k']; tests, also = extract(claims(pde))
        tt = (tests[0][1].split('：')[-1].replace('（用户自评）', '') if tests else '官网写的使用感受')
        log.append((L['id'], pde, tests, also))
        items = [x for x in re.split('[、，,。]', s['ing']) if x.strip()]
        roles = []
        for it in items:
            for r in research.R:
                if re.search(r[1], it, re.I) and not any(x[0].startswith(r[2].split('（')[0]) for x in roles): roles.append((r[2].split('（')[0] + ' ' + r[3].split(' /')[0], r[5].split('。')[0] + '。'))
        roles = roles[:4] or [(x.strip(), '见成分表') for x in items[:4]]
        logic = P._cl(s.get('logic') or ('这款的重点成分：' + '、'.join(x.strip() for x in items[:5]) + '。' + P._cl(s['what']).split('。')[0] + '。'))
        pi = dict(img=L['hero'], tex=L['tex'], how=L['how'], ingimg=[L['key'], L['tex']], test_t=tt, test=tests or NO, also=(also + list(s.get('sell') or []))[:3], logic=logic, roles=roles,
                  faq_more=[tuple(q) for q in (Lx.get('faq') or []) if not re.search('有货|到货|下架|缺货|库存|myAPI|进价', q[0] + q[1]) and tuple(q) not in [tuple(x) for x in (s.get('faq') or [])]][:4 if not s.get('faq') else 3],
                  src=SRC[L['brand']])
        if not s.get('faq') and not pi['faq_more']:
            fb = []
            if Lx.get('chips'): fb.append(('几款怎么选？', '；'.join(Lx['chips'][:3]) + '。'))
            if Lx.get('use'): fb.append(('怎么用比较好？', ' '.join(Lx['use'][:2])))
            if s.get('when'): fb.append(('什么时候用？', str(s['when']) + '。'))
            pi['faq_more'] = fb
        done.append((L['id'], pde, P.build(L['id'], s['k'], pi, f"out_prod/{L['id']}_{pde}")))
for d in done: print(d[0], d[1], len(d[2]))
import json; json.dump(log, open('/tmp/b4_tests.json', 'w'), ensure_ascii=False, indent=0)
