import sys, os, importlib, re
SP='/tmp/claude-0/-home-user/a37f2d08-9a7d-57f5-af76-8485b00e789e/scratchpad'
sys.argv=['mk_inci.py']; os.chdir(SP+'/lrp'); sys.path.insert(0,SP+'/lrp')
import mk_inci as K
mp=K.load('../iecic/IECIC_current.csv')
OKPAT=re.compile(r'(?i)stear|cetearyl|caffeine|coffe|bisabolol|ceteareth')
seen=set(); tot=0; nol=0; nsku=0
for ln in open('/tmp/briefs/queue.tsv'):
    i,mod,tm,look=ln.rstrip('\n').split('\t')
    M=importlib.import_module(mod)
    for L in M.L:
        if L['id']!=i: continue
        for s in L['skus']:
            nsku+=1
            v,src=K.inci_of(i,s)
            if not v: nol+=1; print(f'NOLIST\t{i}\t{s.get("en")}'); continue
            toks=K.split_inci(v)
            for t in toks:
                if K.zh(mp,t): 
                    # suspicious even if matched? no
                    continue
                if OKPAT.search(t) and len(t)<60 and not re.search(r'[a-z][A-Z]',t): continue
                susp = len(t)>70 or re.search(r'[a-z][A-Z]|[!|]|\b[0O]at\b|xtract|\bOi$| l[a-z]',t)
                print(f'{"SUSP" if susp else "UNM"}\t{i}\t{s.get("en","")[:40]}\t{t[:140]}'); tot+=1
print('SKUS',nsku,'NOLIST',nol,'UNMATCHED',tot)
