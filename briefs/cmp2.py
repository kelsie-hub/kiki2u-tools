# compact: python3 -I cmp2.py <lid> <module> <official.json>
import sys, os, json, re, importlib, glob
lid, mod, jp = sys.argv[1:4]
SP='/tmp/claude-0/-home-user/a37f2d08-9a7d-57f5-af76-8485b00e789e/scratchpad'
sys.path[:0]=[SP+'/lrp', SP+'/bv5']; os.chdir(SP+'/lrp')
M=importlib.import_module(mod); L=None
for n in dir(M):
    v=getattr(M,n)
    if isinstance(v,list):
        for x in v:
            if isinstance(x,dict) and x.get('id')==lid and 'skus' in x: L=x
off={str(i.get('pde')):i for i in json.load(open(os.path.join(SP,jp)))}
g=glob.glob('/mnt/project-files/chatgpt-briefs/'+lid+'_*')
if not g or L is None: print('SKIP',lid); sys.exit()
B=open(g[0],encoding='utf-8').read(); print('==',lid)
prev=''
for s in L['skus']:
    o=off.get(re.sub(r'\D','',str(s.get('pde') or s.get('k') or '')))
    m=re.search(r'### '+re.escape(str(s.get('cn')))+r'.*?(?=\n### |\n## )', B, re.S); blk=m.group(0) if m else ''
    w=re.search(r'- 什么时候：([^\n]*)',blk); z=re.search(r'- 规格：([^\n]*)',blk)
    print('#',s.get('cn'),'| BRF',(z.group(1)[:50] if z else '?'),'|',(w.group(1)[:40] if w else '?'))
    if not o: print('   OFF none'); continue
    sig=str(o.get('when_to_use'))+str(o.get('frequency'))+str(o.get('claims'))
    if sig==prev: print('   OFF same |',str(o.get('size'))[:30],'|',str(o.get('made_in'))[:25]); continue
    prev=sig
    print('   OFF',str(o.get('size'))[:40],'|',str(o.get('made_in'))[:30],'|',str(o.get('when_to_use'))[:70],'|',str(o.get('frequency'))[:70])
    c=str(o.get('claims'))
    if re.search(r'\d',c): print('   CLAIMS',c[:330])
