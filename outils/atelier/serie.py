# Essai : 170 observations réelles à plusieurs photos, et des séries mélangées fabriquées avec.
import json,urllib.request,time,sys,random,io,concurrent.futures as cf,numpy as np;sys.path.insert(0,'/home/claude/travail/verif')
import os;os.chdir('/home/claude/travail/verif')
A='/home/claude/aelivenn.github.io/'
g=lambda u:json.load(urllib.request.urlopen(urllib.request.Request('https://api.inaturalist.org/v1/'+u,headers={'User-Agent':'Aelivenn/1.0'}),timeout=60))
R=[]
for tx,n in((3,60),(40151,45),(47158,30),(47126,40),(26036,20),(20978,15),(47170,15)):
    d=g(f'observations?lat=43.3&lng=-1&radius=90&taxon_id={tx}&quality_grade=research&photos=true&photo_license=cc0,cc-by,cc-by-nc,cc-by-sa,cc-by-nc-sa&without_term_value_id=19&hrank=species&per_page=200&order_by=random');time.sleep(1.2);k=0
    for o in d['results']:
        if 2<=len(o['photos']) and k<n:R.append({'t':o['taxon']['id'],'n':o['taxon']['name'],'m':int(o['observed_on'][5:7]),'p':[(p['id'],0,0,p['url'].split('.')[-1].split('?')[0]) for p in o['photos'][:4]]});k+=1
print(len(R),sum(len(r['p']) for r in R),flush=True)
import oeil
C=json.load(open(A+'donnees/catalogue.json'));E={r[0]:r for r in C['e']}
b=oeil.asm('table-vite') if False else open(A+'ia/table-vite.bin','rb').read();k,d=map(int,np.frombuffer(b,'<u4',2));ids=np.frombuffer(b,'<u4',k,8);M=(np.frombuffer(b,'i1',k*d,8+8*k).reshape(k,d)*np.frombuffer(b,'<f4',k,8+4*k)[:,None]).astype('f4')
P=[p for r in R for p in r['p']];from PIL import Image
def im(p):
    b=urllib.request.urlopen(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{p[0]}/medium.{p[3]}',timeout=30).read();i=Image.open(io.BytesIO(b)).convert('RGB');m=min(i.size);o=[]
    for s in(m,m*.6):
        x,y=(i.width-s)/2,(i.height-s)/2;o.append(((np.asarray(i.crop((x,y,x+s,y+s)).resize((224,224),Image.BICUBIC),'f4')/255-oeil.MO)/oeil.EC).transpose(2,0,1))
    return o
with cf.ThreadPoolExecutor(12) as ex:I=list(ex.map(im,P))
Z=[]
for v in I:
    e=[]
    for q in v:x=oeil.S.run(None,{oeil.nom:q[None].astype('f4')})[0].reshape(-1);e.append(x/np.linalg.norm(x))
    e=e[0]+e[1];Z.append(e/np.linalg.norm(e))
n=0
for r in R:
    r['i']=[]
    for _ in r['p']:
        v=Z[n];n+=1;s=100*(M@v);l=[]
        w=np.array([ -1e9 if int(j) not in E else .7*np.log(E[int(j)][6]+1)+1.5*(E[int(j)][7]>>(r['m']-1)&1) for j in ids]);s=(s+w)/1.4;q=np.exp(s-s.max());q/=q.sum();t=np.argsort(-q)[:60];r['i'].append({'v':[round(float(x),4) for x in v],'l':[[float(q[j]),int(ids[j])] for j in t]})
json.dump(R,open('/home/claude/travail/serie.json','w'))
