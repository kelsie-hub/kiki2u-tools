import sys,os,json
from rapidocr_onnxruntime import RapidOCR
from PIL import Image
o=RapidOCR(); root=sys.argv[1]; res={}
for dp,_,fs in os.walk(root):
    for f in sorted(fs):
        if not f.lower().endswith(('.jpg','.jpeg','.png')): continue
        p=os.path.join(dp,f); im=Image.open(p).convert('RGB'); W,H=im.size; out=[]
        for y in range(0,H,1800):
            im.crop((0,y,W,min(H,y+2000))).save('/tmp/qc/t.jpg',quality=92); r,_=o('/tmp/qc/t.jpg'); out+=[x[1] for x in (r or [])]
        res[os.path.relpath(p,root)]=out
json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(root,len(res))
