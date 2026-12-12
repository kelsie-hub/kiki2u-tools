# Export every listing from lrp/*_listings.py into data.json (10 Dec 2026).
import os, sys, glob, json, importlib, io, contextlib
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(S, '..', 'lrp'))
out = {}; mods = {}
for f in sorted(glob.glob(os.path.join(S, '..', 'lrp', '*listings.py'))):
    m = os.path.basename(f)[:-3]
    try:
        with contextlib.redirect_stdout(io.StringIO()): M = importlib.import_module(m)
    except Exception as e: print('skip', m, str(e)[:60]); continue
    for k, v in vars(M).items():
        if isinstance(v, list) and v and isinstance(v[0], dict) and 'id' in v[0] and 'skus' in v[0]:
            for x in v:
                if x['id'] in out: continue
                try:
                    sk = [[s['k'], s['cn']] for s in x['skus']]
                    if 'compare' not in x:
                        x = dict(x); x['compare'] = dict(t=f"{len(x['skus'])} 款怎么选", s='什么时候用、适合谁', cols=['什么时候', '适合'],
                            rows=[(sx['k'], [str(sx.get('when', ''))[:12], (sx['who'][0] if isinstance(sx.get('who'), list) and sx['who'] else str(sx.get('who', '')))[:12]]) for sx in x['skus']])
                    out[x['id']] = dict(title=x['title'], en=x['en'], sub=x['sub'], skus=sk, keyfacts=[list(a)[:2] for a in x.get('keyfacts', [])],
                        compare=dict(t=x['compare'].get('t'), s=x['compare'].get('s'), cols=x['compare']['cols'], rows=[[k2, list(r)] for k2, r in x['compare']['rows']]),
                        day=[list(a)[:2] for a in x.get('day', [])], dayt=x.get('dayt'), facts=[list(a)[:3] for a in x.get('facts', [])], warn=x.get('warn', ''), mod=m)
                except Exception as e: print('bad', x.get('id'), str(e)[:60])
import re as _re
for _v in out.values():  # internal stock-check wording never goes on customer screens
    _v['keyfacts'] = [(['澳洲现货', '澳洲门店在售'] if 'myAPI' in ' '.join(map(str, a)) else a) for a in _v.get('keyfacts', [])]
    _v['facts'] = [a for a in _v.get('facts', []) if 'myAPI' not in ' '.join(map(str, a))]
_bad = [k for k, v in out.items() if _re.search('myAPI|PDE|进价', json.dumps(v, ensure_ascii=False))]
print('internal words left in:', _bad)
json.dump(out, open(os.path.join(S, 'data.json'), 'w'), ensure_ascii=False)
print(len(out)); print(' '.join(sorted(out)))
