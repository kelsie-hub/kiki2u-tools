import sys, os, importlib, re, json
SP='/tmp/claude-0/-home-user/a37f2d08-9a7d-57f5-af76-8485b00e789e/scratchpad'
sys.argv=['mk_inci.py']; os.chdir(SP+'/lrp'); sys.path.insert(0,SP+'/lrp')
import mk_inci as K
mp=K.load('../iecic/IECIC_current.csv')
out={}
for mod,ids in [('listings',['mc02','mc03','mc04','mc05']),('dv_listings',['dv01','dv02','dv03','dv04','dv05']),('ab_listings',['dv06','dv07'])]:
    M=importlib.import_module(mod)
    for L in M.L:
        if L['id'] not in ids: continue
        for s in L['skus']:
            v,src=K.inci_of(L['id'],s)
            if not v: out[(L['id'],s.get('en'))]=('NOLIST',[]); continue
            toks=K.split_inci(v); bad=[t for t in toks if not K.zh(mp,t)]
            out[(L['id'],s.get('en'))]=(len(toks),bad)
tot=0
for (i,e),(n,bad) in out.items():
    print(f'## {i} | {e} | tokens {n} | unmatched {len(bad)}')
    for b in bad: print('   ',b[:160]); tot+=1
print('TOTAL unmatched',tot)
