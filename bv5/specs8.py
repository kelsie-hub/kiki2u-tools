# Self-tan brands (11 Dec 2026): per-product sets only (listing sets are the 9 Dec tan v4).
# Look and photos come from tanv4 (tan_off, symlinked into brand_off). No before/after photos in per-product screens.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tanv4'))
import brandbuild as BB
from brandbuild import Br
import tanspecs as T
_TB = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tanv4', 'tanbuild.py')).read().split('STY={')[1].split('\n}')[0].join(['_STY={', '\n}']), {'Br': lambda **k: k}, _TB)
FM = {'serifi': 'serif', 'sansbl': 'sansb'}
for k, v in _TB['_STY'].items():
    BB.STY[k] = Br(key=k, name=v['name'], fam=v['fam'], wh=max(500, v['w']), wb=400, ink=v['ink'], acc=v['acc'], bg=v['bg2'], bg2=v['bg'], dark=v['dark'],
                   line=tuple(int(a * .25 + 255 * .75) for a in v['acc']), enf=FM.get(v['enf'], v['enf']), upper=v['upper'], tr=v['tr'], al=v['al'], mx=48, r=12,
                   btn='pill', logot=v['logot'], logof=FM.get(v['logof'], v['logof']), logotr=v['logotr'], bar=None)
def _o(t):
    # tanspecs: (file, ay) or (file, ax, ay[, crop]) or (file, 'fit')
    if len(t) == 3 and isinstance(t[2], tuple): return (t[0], t[2], t[1])
    if len(t) == 2: return (t[0], None, t[1] if isinstance(t[1], float) else .5)
    return (t[0], t[3] if len(t) > 3 else None, t[2])
SP = [dict(id=x['id'], brand=x['brand'], hero=_o(x['hero']), key=_o(x['h2']), tex=_o(x['tex']), how=_o(x['how'])) for x in T.SP]
# Keep baked English marketing / claim lines out of per-product slots (checked on a contact sheet 11 Dec).
_FIX = {('lt01', 'how'): (0, .3, 1, 1), ('lt02', 'how'): (0, .3, 1, 1), ('lt03', 'how'): (0, .3, 1, 1), ('lt04', 'how'): (0, .3, 1, 1),
        ('lt04', 'hero'): (0, .45, 1, 1), ('lt03', 'how'): (0, .45, 1, 1),
        ('ce01', 'tex'): (0, .25, 1, 1), ('ce01', 'how'): (0, 0, .46, 1), ('ce02', 'hero'): (.35, 0, 1, 1), ('ce02', 'tex'): (0, .18, 1, 1), ('ce02', 'how'): (0, 0, .46, 1)}
for L in SP:
    for k in ('hero', 'key', 'tex', 'how'):
        if (L['id'], k) in _FIX: L[k] = (L[k][0], _FIX[(L['id'], k)], L[k][2])
