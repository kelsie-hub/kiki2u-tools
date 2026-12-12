# Add 买家评价 screen to RoC per-product sets from /home/user/up/reviews/<listing>.json (10 Dec 2026).
import os, sys, json, glob, re
sys.argv = sys.argv[:1]
import product as P, specs, brandbuild as BB
import roc_listings as R
LL = [v for k, v in vars(R).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]][0]
b = BB.STY['RoC']; made = []
for f in sorted(glob.glob('/home/user/up/reviews/roc0*.json')):
    d = json.load(open(f)); Lx = next(l for l in LL if l['id'] == d['listing']); L = next(x for x in specs.SP if x['id'] == d['listing'])
    for p in d['products']:
        if not p['use']: continue
        s = next(x for x in Lx['skus'] if x['k'] == p['k']); pde = p['k'][3:]
        out = f"out_prod/{d['listing']}_{pde}"; n = max(int(x[2:4]) for x in os.listdir(out) if x.startswith('单品') and '买家评价' not in x)
        host = re.sub(r'^https?://(www\.)?', '', p['url']).split('/')[0]
        note = ('（' + p['same_formula_note'] + '）') if p.get('same_formula_note') else ''
        rv = dict(avg=p['stars'], count=f"{p['count']:,} 条评价 · 美国 Ulta Beauty", src=f"{host} 商品页{note}，{p['checked'][8:]} Dec 2026 查看",
                  quotes=[dict(star=q['star'], who=q['who'], cn=q['cn'], en=q['en']) for q in p['quotes']])
        nm = f'单品{n+1:02d}-买家评价'; P.p_review(b, L, s, dict(reviews=rv)).save(f'{out}/{nm}.jpg', quality=92); made.append(f'{out}/{nm}.jpg')
print(len(made)); print('\n'.join(made))
