# Shared loop for per-product sets (10 Dec 2026).
import re
import product as P, specs, specs2, specs3, specs4, specs5, specs6, specs7, specs8, research
def run(brand, T, SRC, lids=None, pi_fix=None):
    done = []
    for L in specs.SP + specs2.SP + specs3.SP + specs4.SP + specs5.SP + specs6.SP + specs7.SP + specs8.SP:
        if L['brand'] != brand or (lids and L['id'] not in lids): continue
        R = __import__(P.MOD[brand]); LL = [v for kk, v in vars(R).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]][0]
        LX = next(l for l in LL if l['id'] == L['id'])
        for s in LX['skus']:
            tt, tests, also = T.get(s['k'], ('官网写的使用感受', [('✓', '官网没有公布测试数字')], []))
            items = [x for x in re.split('[、，,。]', s['ing']) if x.strip()]
            roles = []
            for it in items:
                for r in research.R:
                    if re.search(r[1], it, re.I) and not any(x[0].startswith(r[2].split('（')[0]) for x in roles): roles.append((r[2].split('（')[0] + ' ' + r[3].split(' /')[0], r[5].split('。')[0] + '。'))
            roles = roles[:4] or [(x.strip(), '见成分表') for x in items[:4]]
            logic = s.get('logic') or ('这款的重点成分：' + '、'.join(x.strip() for x in items[:5]) + '。' + s['what'].split('。')[0] + '。')
            pi = dict(img=L['hero'], tex=L['tex'], how=L['how'], ingimg=[L['key'], L['tex']], test_t=tt, test=tests, also=(also + list(s.get('sell') or []))[:3], logic=logic, roles=roles, faq_more=([] if s.get('faq') else [tuple(q) for q in (LX.get('faq') or [])][:4]), src=SRC)
            if pi_fix: pi_fix(L, s, pi)
            pde = re.sub(r'^[a-z]+', '', s['k'])
            done.append((L['id'], pde, P.build(L['id'], s['k'], pi, f"out_prod/{L['id']}_{pde}")))
    return done
