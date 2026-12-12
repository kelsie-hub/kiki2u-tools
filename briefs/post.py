import glob
DATA='\n## 数据说话 Numbers first\n- Every screen leads with ONE big numeral taken from this brief (concentration %, size, count of SKUs or ingredients, test numbers with their source line, usage amount, founding year). Never invent a number; if this brief has none for a screen, use the size or the count.\n- Fill each screen: big product, big numeral, body text at least 30px on a 1080-wide image. No near-empty screens.\n'
NOTE='\n> 全成分说明：英文来自官网/包装；中文名按 NMPA《已使用化妆品原料目录》逐个对照，不是中文背标原文。12 Dec 已逐行清理英文粘连和错字。标「中文名见包装」的只写英文。\n'
for f in sorted(glob.glob('/mnt/project-files/chatgpt-briefs/*.md')+glob.glob('/mnt/project-files/chatgpt-briefs/_待检查/*.md')):
    b=f.split('/')[-1]
    if b.startswith(('ClearSkincare08','Medicube01','LRP01')): continue
    s=open(f).read()
    if '数据说话 Numbers first' not in s: k=s.find('\n## '); s=s[:k]+DATA+s[k:]
    if '全成分说明' not in s: k=s.find('\n## 全成分中英对照'); k2=s.find('\n',k+1); s=s[:k2+1]+NOTE+s[k2+1:]
    open(f,'w').write(s); print('ok',b)
