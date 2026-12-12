# 买家评价 for brands built via specs3–8: python3 rev_tan.py <picks.py> <parsed.json> <label-map json>
import os, sys, json, re, glob
PK, PJ = sys.argv[-2], sys.argv[-1]; sys.argv = sys.argv[:1]
import product as P, brandbuild as BB
exec(open(PK).read())
D = json.load(open(PJ)); idx = {p['k']: (b, p) for b, ps in D.items() for p in ps}
LBL = {'StTropez': 'St.Tropez 官网', 'LovingTan': 'Loving Tan 官网', 'BondiSands': 'Bondi Sands 官网'}
SRCN = {'StTropez': 'St.Tropez 官网商品页买家评价', 'LovingTan': 'Loving Tan 官网商品页买家评价（已验证买家）', 'BondiSands': 'Bondi Sands 官网商品页买家评价'}
SP = P.specs.SP + P.specs2.SP + P.specs3.SP + P.specs4.SP + P.specs5.SP + P.specs6.SP + P.specs7.SP + P.specs8.SP
made, log = [], []
for k, qs in PICKS.items():
    br, p = idx[k]
    outs = [o for o in glob.glob(f'out_prod/*_{k}') if os.path.isdir(o)]
    for out in outs:
        lid = os.path.basename(out).split('_')[0]
        L = next(x for x in SP if x['id'] == lid); b = BB.STY[L['brand']]
        R = __import__(BB.DATA[lid].get('mod') or P.MOD[L['brand']])
        LL = [v for kk, v in vars(R).items() if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0]][0]
        s = next(x for x in next(l for l in LL if l['id'] == lid)['skus'] if re.sub(r'\D', '', x['k']) == k or x['k'].lower().endswith(k))
        n = max(int(x[2:4]) for x in os.listdir(out) if x.startswith('单品') and '买家评价' not in x)
        lf = globals().get('LF', {}).get(k); url = lf or p['url']; lbl = 'LOOKFANTASTIC 英国' if lf else LBL[br]; srcn = 'LOOKFANTASTIC 英国商品页买家评价' if lf else SRCN[br]
        rv = dict(avg=p['avg'], count=f"{p['n']:,} 条评价 · {lbl}", src=f"{srcn}（{url.split('/')[2]}），11 Dec 2026 查看",
                  quotes=[dict(star=p['q'][i]['star'], who=re.sub(r'\s*\(.*?\)', '', p['q'][i]['who']), cn=cn, en=en) for i, en, cn in qs])
        nm = f'单品{n+1:02d}-买家评价'; P.p_review(b, L, s, dict(reviews=rv)).save(f'{out}/{nm}.jpg', quality=92); made.append(f'{out}/{nm}.jpg')
        log.append(dict(listing=lid, brand=br, k=k, use=True, source=srcn, url=url, checked='11 Dec 2026', stars=p['avg'], count=p['n'], quotes=rv['quotes']))
for k, v in globals().get('DIRECT', {}).items():
    for out in [o for o in glob.glob(f'out_prod/*_{k}') if os.path.isdir(o)]:
        lid = os.path.basename(out).split('_')[0]
        L = next(x for x in SP if x['id'] == lid); b = BB.STY[L['brand']]
        R = __import__(BB.DATA[lid].get('mod') or P.MOD[L['brand']])
        LL = [vv for kk, vv in vars(R).items() if isinstance(vv, list) and vv and isinstance(vv[0], dict) and 'id' in vv[0]][0]
        s = next(x for x in next(l for l in LL if l['id'] == lid)['skus'] if re.sub(r'\D', '', x['k']) == k or x['k'].lower().endswith(k))
        n = max(int(x[2:4]) for x in os.listdir(out) if x.startswith('单品') and '买家评价' not in x)
        rv = dict(avg=v['avg'], count=f"{v['n']:,} 条评价 · {v['label']}", src=f"{v['srcn']}（{v['url'].split('/')[2]}），11 Dec 2026 查看",
                  quotes=[dict(star=a, who=w, cn=cn, en=en) for a, w, en, cn in v['quotes']])
        nm = f'单品{n+1:02d}-买家评价'; P.p_review(b, L, s, dict(reviews=rv)).save(f'{out}/{nm}.jpg', quality=92); made.append(f'{out}/{nm}.jpg')
        log.append(dict(listing=lid, k=k, use=True, source=v['srcn'], url=v['url'], checked='11 Dec 2026', stars=v['avg'], count=v['n'], quotes=rv['quotes']))
json.dump(log, open(globals().get('LOGF', '/tmp/rev_tan_log.json'), 'w'), ensure_ascii=False, indent=1)
print(len(made)); print('\n'.join(made))
