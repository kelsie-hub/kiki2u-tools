# usage: python3 -I cmp.py <lid> <module> <official.json>  -> prints official facts per SKU next to the brief's SKU block
import sys, os, json, re, importlib, glob
lid, mod, jp = sys.argv[1:4]
SP='/tmp/claude-0/-home-user/a37f2d08-9a7d-57f5-af76-8485b00e789e/scratchpad'
sys.path[:0]=[SP+'/lrp', SP+'/bv5']; os.chdir(SP+'/lrp')
M=importlib.import_module(mod)
L=None
for n in dir(M):
    v=getattr(M,n)
    if isinstance(v,dict) and lid in v and isinstance(v[lid],dict) and 'skus' in v[lid]: L=v[lid]
    if isinstance(v,list):
        for x in v:
            if isinstance(x,dict) and x.get('id')==lid and 'skus' in x: L=x
if L is None: print('NO LISTING', [n for n in dir(M) if not n.startswith('_')]); sys.exit()
off={str(i.get('pde')):i for i in json.load(open(os.path.join(SP,jp)))}
bf=glob.glob('/mnt/project-files/chatgpt-briefs/'+lid+'_*')[0]; B=open(bf,encoding='utf-8').read()
print('BRIEF', os.path.basename(bf)); print('\n'.join(B.split('## 每款')[0].split('\n')[14:30]))
for s in L['skus']:
    p=str(s.get('pde') or s.get('k') or ''); o=off.get(re.sub(r'\D','',p)) 
    print('\n#####', p, s.get('cn'), '|', s.get('en'))
    sig=str([o.get(k) for k in ['how_to_use','claims','frequency']]) if o else ''
    if o and sig==globals().get('PREV'): print('  OFF same as above | size',o.get('size'),'|',str(o.get('made_in'))[:40])
    elif o:
        PREV=sig
        for k in ['size','made_in','when_to_use','frequency','claims']:
            print('  OFF',k,':',str(o.get(k))[:(520 if k=='claims' else 200)])
    else: print('  OFF: none')
    m=re.search(r'### '+re.escape(str(s.get('cn')))+r'.*?(?=\n### |\n## )', B, re.S)
    if m:
        for ln in m.group(0).split('\n'):
            if re.match(r'- (规格|什么时候|卖点|品牌公布|品牌说法)',ln): print('  BRF',ln[:230])
    else: print('  BRF: block not found')
