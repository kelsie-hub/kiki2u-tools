# batch runner: python3 -I runq.py  (reads /tmp/briefs/queue.tsv: id \t module \t tmod \t look ; skips ids already having a brief)
import sys, os, glob, time, io, contextlib
SP='/tmp/claude-0/-home-user/a37f2d08-9a7d-57f5-af76-8485b00e789e/scratchpad'
sys.path.insert(0, SP+'/lrp'); os.chdir(SP+'/lrp'); sys.argv=['mk_inci.py']
import mk_inci as K
_load=K.load; _c={}
K.load=lambda p: _c.setdefault(p, _load(p))
src=open('/tmp/briefs/gen_brief.py').read()
t0=time.time(); budget=float(os.environ.get('BUDGET','520'))
for ln in open('/tmp/briefs/queue.tsv'):
    if not ln.strip(): continue
    i,mod,tm,look=ln.rstrip('\n').split('\t')
    if glob.glob(f'/mnt/project-files/chatgpt-briefs/{i}_*') and not os.environ.get('FORCE'): continue
    if time.time()-t0>budget: print('BUDGET stop before',i); break
    sys.argv=['gen_brief.py',i,mod,look]+([tm] if tm else [])
    try:
        with contextlib.redirect_stdout(io.StringIO()): exec(compile(src,'gen_brief.py','exec'),{'__name__':'__main__'})
        print('ok',i,round(time.time()-t0))
    except Exception as e: print('ERR',i,repr(e)[:200])
    os.chdir(SP+'/lrp')
print('END')
