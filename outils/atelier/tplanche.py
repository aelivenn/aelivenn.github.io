import json,sys,io,os,urllib.request,concurrent.futures as cf
from PIL import Image,ImageDraw
import warnings;warnings.filterwarnings('ignore')
D='/home/claude/travail/plus/';A='/home/claude/aelivenn.github.io/'
C=json.load(open(A+'donnees/catalogue.json'));E={r[0]:r for r in C['e']};M={r[0]:r for r in C.get('m',[])} if 'm' in C else {}
V={p[2][0] for p in json.load(open(A+'outils/traces-choix.json'))}
import re
NON=re.compile(r'^(Equus|Bos|Ovis aries|Capra hircus|Canis familiaris|Canis lupus familiaris|Felis catus|Gallus gallus|Sus domesticus|Apis|Bombus|Numida|Meleagris gallopavo|Homo)')
T=[json.loads(l) for l in open(D+'tr.jsonl')]
O={'empreinte':0,'crotte':1,'plume':2,'oeuf':3,'poil':4,'mue':5,'construction':6,'galle':7,'mine':8}
L=[]
for t in T:
    if NON.match(t['l']) or not t['p']:continue
    P=[p for p in t['p'] if p[0] not in V]
    seen=set();Q=[]
    for p in P:
        if p[4] in seen:continue
        seen.add(p[4]);Q.append(p)
    if Q:L.append((O[t['s']],t['s'],t['g'],t['i'],t['l'],t.get('f') or '',Q[:3]))
L.sort(key=lambda x:(x[0],x[2] or ''))
json.dump(L,open(D+'tliste.json','w'))
def im(p):
    f=D+f'ti/{p[0]}.jpg'
    if not os.path.exists(f):
        for k in range(3):
            try:
                b=urllib.request.urlopen(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{p[0]}/small.{p[1]}',timeout=30).read();open(f,'wb').write(b);break
            except Exception as e:x=e
        else:return None
    try:return Image.open(f).convert('RGB')
    except Exception:return None
def pl(n,lot,W=126,cols=6,rows=11):
    o=Image.new('RGB',(cols*(3*W+8),rows*(W+16)),'white');d=ImageDraw.Draw(o)
    J=[(k,j,p) for k,x in enumerate(lot) for j,p in enumerate(x[6])]
    with cf.ThreadPoolExecutor(24) as ex:I=list(ex.map(lambda q:im(q[2]),J))
    for (k,j,p),i in zip(J,I):
        x=(k%cols)*(3*W+8)+j*W;y=k//cols*(W+16)+14
        if i is None:continue
        s=min(i.size);i=i.crop(((i.width-s)//2,(i.height-s)//2,(i.width+s)//2,(i.height+s)//2)).resize((W-2,W-2));o.paste(i,(x,y))
    for k,x in enumerate(lot):d.text(((k%cols)*(3*W+8)+2,k//cols*(W+16)+1),f"{n+k} {x[1][:4]} {(x[5] or x[4])[:38]}",fill='black',font_size=12)
    return o
if __name__=='__main__':
    os.makedirs(D+'ti',exist_ok=True);N=66;print(len(L),sum(len(x[6]) for x in L));a,b=int(sys.argv[1]),int(sys.argv[2])
    for q in range(a,b):
        if q*N<len(L):pl(q*N,L[q*N:q*N+N]).save(D+f'tp{q}.jpg',quality=82);print(q)
