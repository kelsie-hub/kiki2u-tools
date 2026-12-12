import sys,glob,re
k,note=sys.argv[1],sys.argv[2]
f=glob.glob('/mnt/project-files/chatgpt-briefs/'+k+'_*')[0]; s=open(f,encoding='utf-8').read()
s2=re.sub(r'\*\*核对状态：[^\n]*\*\*','**核对状态：官网逐条核对 12 Dec（'+note+'；对的是 7–10 Dec 存下的官网笔记，不是今天重新打开网页）**',s,count=1)
assert s2!=s; open(f,'w',encoding='utf-8').write(s2); print('marked',k)
