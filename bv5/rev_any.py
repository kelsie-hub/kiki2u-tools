# 买家评价 screen for any brand's per-product sets: python3 rev_any.py <Brand> <glob prefix> <count label>
import os, sys, json, glob, re
BR, PFX, LBL = sys.argv[1], sys.argv[2], sys.argv[3]; sys.argv = sys.argv[:1]
import product as P, specs, specs2, brandbuild as BB
R = __import__(P.MOD[BR])
LL = [v for k, v in vars(R).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]][0]
b = BB.STY[BR]; made = []
for f in sorted(glob.glob(f'/home/user/up/reviews/{PFX}*.json')):
    d = json.load(open(f)); LLx = LL if any(l['id'] == d['listing'] for l in LL) else [v for k, v in vars(__import__('listings')).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]][0]
    Lx = next(l for l in LLx if l['id'] == d['listing']); L = next(x for x in specs.SP + specs2.SP if x['id'] == d['listing'])
    for p in d['products']:
        if not p['use']: continue
        s = next(x for x in Lx['skus'] if (x['k'] == p['sku'] if p.get('sku') else re.sub(r'\D', '', x['k']) == p['k'])); pde = p.get('folder') or p['k']
        out = f"out_prod/{d['listing']}_{pde}"; n = max(int(x[2:4]) for x in os.listdir(out) if x.startswith('单品') and '买家评价' not in x)
        rv = dict(avg=p['stars'], count=f"{p['count']:,} 条评价 · {LBL}", src=f"{p['source']}，{p['checked']} 查看",
                  quotes=[dict(star=q['star'], who=q['who'], cn=q['cn'], en=q['en']) for q in p['quotes']])
        nm = f'单品{n+1:02d}-买家评价'; P.p_review(b, L, s, dict(reviews=rv)).save(f'{out}/{nm}.jpg', quality=92); made.append(f'{out}/{nm}.jpg')
print(len(made)); print('\n'.join(made))
