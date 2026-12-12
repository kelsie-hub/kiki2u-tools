# Per-product sets for all RoC products (10 Dec 2026), test data from roc_fill (official AU/US pages).
import os, re, sys, glob
sys.argv = sys.argv[:1]
import product as P, specs, research
S = os.path.dirname(os.path.abspath(__file__))
FILL = {}
for f in glob.glob(os.path.join(S, '..', 'roc_fill', 'RoC0*_官网逐条对照.md')):
    for sec in open(f).read().split('\n## ')[1:]:
        m = re.search(r'PDE (\d+)', sec.split('\n')[0])
        if not m: continue
        t = re.search(r'\*\*品牌测试结果（官网）\*\*\n(.*?)(\n\*\*|\n来源|\Z)', sec, re.S); a = re.search(r'\*\*官网还写了\*\*\n(.*?)(\n\n|\n来源|\Z)', sec, re.S)
        FILL[m.group(1)] = ([x[2:].strip() for x in t.group(1).strip().split('\n') if x.startswith('- ')] if t else [],
                            [x[2:].strip() for x in a.group(1).strip().split('\n') if x.startswith('- ')] if a else [])
def big(t):
    m = re.search(r'(\d+(?:\.\d+)?)\s*%', t) or re.search(r'(\d+)\s*倍', t) or re.search(r'(\d+)\s*小时', t) or re.search(r'(\d) 个人里 (\d)', t)
    if not m: return '✓'
    if '%' in m.group(0): return m.group(1) + '%'
    if '倍' in m.group(0): return m.group(1) + 'x'
    if '小时' in m.group(0): return m.group(1) + 'h'
    return f'{m.group(2)}/{m.group(1)}'
import roc_listings as R
LL = [v for k, v in vars(R).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]][0]
IMG = {L['id']: L for L in specs.SP}
done = []
for Lx in LL:
    L = IMG[Lx['id']]
    for s in Lx['skus']:
        pde = s['k'].replace('roc', ''); tests, also = FILL.get(pde, ([], []))
        items = [{'cn': x, 'en': ''} for x in re.split('[、，,。]', s['ing']) if x]
        roles = []
        for it in items:
            for r in research.R:
                if re.search(r[1], it['cn'], re.I) and not any(x[0].startswith(r[2].split('（')[0]) for x in roles): roles.append((r[2].split('（')[0] + ' ' + r[3].split(' /')[0], r[5].split('。')[0] + '。'))
        roles = roles[:4] or [(x['cn'], '见成分表') for x in items[:4]]
        logic = s.get('logic') or ('这款的重点成分：' + '、'.join(x['cn'] for x in items[:5]) + '。' + s['what'].split('。')[0] + '。')
        pi = dict(img=L['hero'], tex=L['tex'], how=L['how'], ingimg=[L['key'], L['tex']],
                  test_t=re.split('[，,（]', tests[0])[0][:20] if tests else '官网写的使用感受',
                  test=[(big(t), t) for t in tests[:4]] or [('✓', '官网没有给出测试数字')],
                  also=also[:3] or list(s.get('sell') or [])[:3], logic=logic, roles=roles, faq_more=[])
        out = os.path.join(S, 'out_prod', f"{Lx['id']}_{pde}")
        done.append((Lx['id'], pde, P.build(Lx['id'], s['k'], pi, out)))
print(len(done)); [print(d[0], d[1], len(d[2])) for d in done]
