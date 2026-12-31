# Où est l'animal dans chaque portrait ? -> cadre/c.jsonl : id photo, boîte en %, w/h, part du sujet, bords touchés
import json,io,sys,os,threading,queue,requests,numpy as np
sys.path.insert(0,'plus');from sil import u2
from PIL import Image
from scipy import ndimage as nd
D='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(D+'catalogue.json'));M=json.load(open(D+'monde.json'))
L=[r[9] for r in sorted((r for r in C['e'] if r[9] and r[6]),key=lambda r:-r[6])]+[r[9] for r in sorted((r for r in C['e'] if r[9] and not r[6]),key=lambda r:-(r[5] or 0))]+[r[7] for r in M['e'] if r[7]]
F='cadre/c.jsonl';vu=set(json.loads(l)[0] for l in open(F)) if os.path.exists(F) else set();L=[p for p in L if p[0] not in vu]
if os.path.exists('cadre/dabord.json'):A=[p for p in json.load(open('cadre/dabord.json')) if p[0] not in vu];L=A+L
print(len(L),flush=True);q=queue.Queue(60);it=iter(L);v=threading.Lock();S=requests.Session()
def tire():
    while 1:
        with v:p=next(it,None)
        if p is None:q.put(None);return
        for e in range(3):
            try:
                r=S.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{p[0]}/small.{p[1]}',timeout=30)
                if r.ok:q.put((p[0],Image.open(io.BytesIO(r.content)).convert('RGB')))
                break
            except Exception:pass
for _ in range(6):threading.Thread(target=tire,daemon=True).start()
m=u2(1);f=open(F,'a');n=fin=0
while fin<6:
    x=q.get()
    if x is None:fin+=1;continue
    i,im=x;a=np.asarray(m(im))>127;l,k=nd.label(a)
    if k:
        t=nd.sum(a,l,range(1,k+1));a=np.isin(l,[j+1 for j in range(k) if t[j]>.15*t.max()])
        ys,xs=np.where(a);h,w=a.shape;B=[xs.min()/w,ys.min()/h,(xs.max()+1)/w,(ys.max()+1)/h];b=[round(100*c) for c in B]
        bo=[round(100*float(c)) for c in (a[:,0].mean(),a[0].mean(),a[:,-1].mean(),a[-1].mean())]
        f.write(json.dumps([i,b,round(100*w/h),round(100*float(a.mean()),1),bo])+'\n')
    else:f.write(json.dumps([i,None,round(100*im.width/im.height),0,None])+'\n')
    n+=1
    if n%50==0:f.flush()
    if n%500==0:print(n,flush=True)
f.close();print('fini',flush=True)
