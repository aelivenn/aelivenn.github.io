# Pour chaque portrait laid : cherche une belle photo de la même espèce (observation confirmée, vivant, licence libre).
import json,sys,os,time,re,numpy as np
sys.path.insert(0,'/home/claude/travail/beau');os.chdir('/home/claude/travail/clip');A=sys.argv;sys.argv=['x'];sys.path.insert(0,'.')
import c,requests;from app1 import *;from concurrent.futures import ThreadPoolExecutor as T
SEUIL=float(A[1]);OUT=A[2];K,E=charge();m,M=modele(K,E);p=M.predict_proba(E-m)[:,1];Y=etiq();b=np.load('/home/claude/travail/beau/t.npz')['b'];bm=E@b.T;mu_,sd_=bm.mean(0),bm.std(0);R='/home/claude/aelivenn.github.io/donnees/'
C=json.load(open(R+'catalogue.json'));W=json.load(open(R+'monde.json'));cur={**{r[0]:(r[7],C['g'][r[3]],r[1]) for r in W['e'] if r[7]},**{r[0]:(r[9],C['g'][r[3]],r[1]) for r in C['e'] if r[9]}};S=requests.Session();ret=set(json.load(open(R+'photos-retirees.json')))
KO=re.compile(r'\b(dead|mort[es]?|muert\w*|carcass|cadavre|roadkill|killed|caught|catch|trap\w*|hook\w*|fishing|specimen|museum|pinned|necrops\w*|remains|skull|bones?|skin of|captive|zoo|aquarium|hunt\w*|shot by)\b',re.I);LIB='cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa';LK=C['k']
def emb(a):
    a=a.resize((224,224),c.Image.BICUBIC);v=c.ses.run(['image_embeds'],{'pixel_values':((np.asarray(a,'f4')/255-c.mu)/c.sd).transpose(2,0,1)[None]})[0][0];return v/np.linalg.norm(v)
fait={json.loads(l)['t'] for l in open(OUT)} if os.path.exists(OUT) else set();L=[]
for i,k in enumerate(K):
    if k[3]=='f' or k[2] not in cur or cur[k[2]][0][0]!=k[0] or k[2] in fait:continue
    q=Y.get(k[0]);s=1 if q==1 else 0 if q==0 else p[i]
    if s>SEUIL:L.append((s,i,k))
L.sort(key=lambda x:-x[0]);print(len(L),flush=True)
with T(8) as X,open(OUT,'a') as O:
    for n,(s,i,k) in enumerate(L):
        g=cur[k[2]][1];an=g in('Aves','Mammalia','Reptilia','Amphibia','Actinopterygii','Insecta','Arachnida','Mollusca','Animalia');F=[];vu=set()
        for q in(dict(order_by='votes',per_page=30),):
            try:time.sleep(1);J=S.get('https://api.inaturalist.org/v1/observations',params=dict(q,taxon_id=k[2],quality_grade='research',photo_license=LIB,photos='true'),timeout=60).json()['results']
            except Exception:continue
            for o in J:
                if an and any(x.get('controlled_attribute_id')==17 and x.get('controlled_value_id')==19 for x in o.get('annotations',[])) or KO.search((o.get('description') or '')+' '+' '.join(o.get('tags') or [])):continue
                for f in o['photos'][:2]:
                    if f.get('license_code') in LIB.split(',') and f['id'] not in ret and f['id'] not in vu and 'open-data' in f['url'] and f['id']!=k[0]:
                        vu.add(f['id']);F.append([f['id'],f['url'].rsplit('.',1)[-1].split('?')[0],((re.match(r'\(c\)\s*(.+?),\s',f.get('attribution') or '') or [0,None])[1] or o['user'].get('name') or o['user']['login'])[:60],LK.index(f['license_code']),o['id'],o.get('faves_count') or 0])
        F=F[:16];N=[]
        for f,a in X.map(c.g,F):
            if a is None:continue
            e=emb(a);u=float(M.predict_proba((e-m)[None])[0,1]);v=float(((e@b.T-mu_)/sd_).mean());N.append((v-3*u+min(f[5],10)*.03,u,v,f))
        N.sort(key=lambda x:-x[0]);vb=float(((E[i]@b.T-mu_)/sd_).mean());O.write(json.dumps({'t':k[2],'s':round(float(s),2),'v':round(vb,2),'av':k[0],'c':[[round(x[0],2),round(x[1],2),round(x[2],2)]+x[3] for x in N[:3]]},ensure_ascii=False)+'\n');O.flush()
        if n%50==0:print(n,len(L),time.strftime('%T'),flush=True)
print('fini')
