"""Silhouettes : découpe chaque espèce d'ici dans sa photo de fiche, puis la réduit à un contour simple. Essaie d'autres photos si la découpe est mauvaise."""
import json,sys,os,threading,queue,cv2
sys.path.insert(0,'plus');from sil import *
R='/home/claude/aelivenn.github.io/';K=json.load(open(R+'donnees/catalogue.json'));G=json.load(open(R+'donnees/groupes.json'));F='plus/sil.jsonl';PR=[0,1,2,3,8,9,7,6,5,11,12]
fait={json.loads(l)['i'] for l in open(F) if l.endswith('\n') and l[0]=='{'} if os.path.exists(F) else set()
P2=len(sys.argv)>1;SC={};TXP={}
if P2:
    for l in open(F):d=json.loads(l);SC[d['i']]=max(d['s'],SC.get(d['i'],0))
    for l in open('plus/taxa.jsonl'):t=json.loads(l);TXP[t['i']]=[(p[0],p[1]) for p in t['p'] if p[3] in('cc0','cc-by','cc-by-sa','cc-by-nc','cc-by-nc-sa') and p[6]]
n={'':0};rang={}
for r in sorted(K['e'],key=lambda r:-r[6]):
    k=G['e'].get(str(r[0]));
    if k is None:continue
    n[k]=n.get(k,0)+1
    if P2:
        if n[k]>40 or r[3]<4 or SC.get(r[0],0)>=(.38 if r[3]==8 else .5):continue
    elif r[0] in fait or n[k]>60:continue
    rang[r[0]]=n[k]
# les plus vus de chaque groupe d'abord
L=sorted([r for r in K['e'] if r[0] in rang],key=lambda r:(0 if r[3]<4 else 1+rang[r[0]]//25,PR.index(r[3])));print(len(L),flush=True)
def photos(r):
    if P2:return [x for x in TXP.get(r[0],[]) if not r[9] or x[0]!=r[9][0]][:3]
    p=[]
    if r[9]:p.append((r[9][0],r[9][1]))
    f=R+f'donnees/fiches/{r[0]}.json'
    if os.path.exists(f):p+=[(x['i'],x['e']) for x in json.load(open(f)).get('photos',[]) if x.get('c') in('portrait','adulte','mâle','femelle','vol',None)]
    return list(dict.fromkeys(p))[:4]
S=requests.Session()
def lit(p):
    try:return Image.open(io.BytesIO(S.get(f"https://inaturalist-open-data.s3.amazonaws.com/photos/{p[0]}/medium.{p[1]}",timeout=30).content)).convert('RGB')
    except Exception:return None
def note(m):
    a=np.asarray(m).astype('f4')/255;b=(a>.5).astype('u1');h,w=b.shape
    if b.sum()<h*w*.012:return 0,None
    nb,lab,st,_=cv2.connectedComponentsWithStats(b);g=1+st[1:,4].argmax();garde=np.isin(lab,[i for i in range(1,nb) if st[i,4]>=.12*st[g,4]]).astype('u1');A=garde.sum()/(h*w)
    flou=((a>.12)&(a<.88)).sum()/max(1,garde.sum());bord=(garde[0].mean()*w+garde[-1].mean()*w+garde[:,0].mean()*h+garde[:,-1].mean()*h)/(2*(w+h))
    s=1-min(.6,flou*1.2)-min(.6,bord*3)-(.35 if A>.65 else 0)-(.2 if A<.03 else 0)-.06*max(0,len(np.unique(lab*garde))-2);return float(s),garde
def trace(g):
    ys,xs=np.where(g);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;c=g[y0:y1,x0:x1];h,w=c.shape;k=600/max(h,w);c=cv2.resize(c*255,(max(8,int(w*k)),max(8,int(h*k))),interpolation=cv2.INTER_CUBIC);c=cv2.GaussianBlur(cv2.copyMakeBorder(c,8,8,8,8,cv2.BORDER_CONSTANT),(0,0),3);c=(c>127).astype('u1');H,W=c.shape
    C,_=cv2.findContours(c,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);z=max(H,W);ox,oy=(z-W)/2,(z-H)/2;o='';
    for q in sorted(C,key=cv2.contourArea,reverse=True)[:14]:
        if cv2.contourArea(q)<140:continue
        p=cv2.approxPolyDP(q,1.7,True)[:,0]
        if len(p)<4:continue
        p=[(round((x+ox)/z*200),round((y+oy)/z*200)) for x,y in p];o+='M'+' '.join(f'{x},{y}' for x,y in p)+'Z'
    return o
A=isnet(2);U=u2(2);out=open(F,'a');Q=queue.Queue(12)
def charge():
    for r in L:
        p=photos(r);Q.put((r,p,lit(p[0]) if p else None))
    Q.put(None)
threading.Thread(target=charge,daemon=True).start();t0=time.time();k=0
while (x:=Q.get()):
    r,p,im=x;best=(0,None,0)
    for j,ph in enumerate(p):
        if j:im=lit(ph)
        if im is None:continue
        s,g=note(U(im)) if r[3]>3 and r[3]!=8 else (0,None)
        if s<(.8 if r[3]<4 else .6):
            s2,g2=note(A(im))
            if s2>s:s,g=s2,g2
        if s>best[0]:best=(s,g,ph[0])
        if s>(.72 if r[3]<4 else .45 if r[3]==8 else .6):break
    out.write(json.dumps({'i':r[0],'s':round(best[0],2),'p':best[2],'d':trace(best[1]) if best[1] is not None else ''})+'\n');k+=1
    if k%20==0:out.flush();print(k,round(time.time()-t0),flush=True)
print('fini')
