"""Fabrique les paysages de l'accueil à partir de la liste choisie à l'œil (outils/paysages-choix.json : id -> [saisons, x, y, lieu?])."""
import json,re,io,os,sys,requests
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageOps
W='/home/claude/travail/';O={}
for l in open(W+'pays/obs.jsonl'):
    try:x=json.loads(l);O[x[0]]=x
    except:pass
for L in json.load(open(W+'accueil/tri.json')).values():
    for x in L:O.setdefault(x[0],[x[0],x[1].rsplit('.',1)[-1]]+x[2:])
for x in json.load(open('outils/paysages-eau.json')):O[x[0]]=x
CL={}
for l in open(W+'clip/c.jsonl'):
    a=json.loads(l);CL[a[0]]={2:'l',3:'o',4:'o',8:'r',10:'r'}.get(a[2],'f')
K_=json.load(open('donnees/catalogue.json'));GA={r[0]:{'Aves':'b','Mammalia':'m','Insecta':'i'}.get(K_['g'][r[3]],'b') for r in K_['e']}
def lieu(x):
    p=x[6] or '';la,lo=map(float,x[7].split(','))
    es=bool(re.search(r'Navarr|Nafarroa|Huesca|Espa|Spain|Gipuzkoa|Guip|, ES|Arag|Zaragoza',p))
    if es:
        pay='Navarre' if re.search('Navar|Nafar',p) else 'Pays basque sud' if re.search('Gipuz|Guip',p) else 'Aragon'
        m=re.search(r'\b(?:31|20|22)\d{3} ([^,]+),',p);n=m and m[1].split('/')[0].strip()
        if not n:
            q=[a.strip() for a in p.split(',')];i=next((k for k,a in enumerate(q) if re.match(r'(Navarr|Huesca|Gipuz|Guip|Comunidad|Arag)',a)),0)
            if i>0 and not re.search(r'\d|Parque|Park|Valles|Calle|Camino|Carret',q[i-1]):n=q[i-1]
        if n:return f'{n}, {pay}'
        if pay=='Aragon':return 'Vallées d’Ansó et de Hecho, Aragon' if lo<-.66 else 'Haute vallée de Canfranc, Aragon' if lo<-.45 else 'Le Portalet, côté aragonais' if lo<-.33 else 'Vallée de Tena, Aragon'
        return 'Montagnes de Navarre' if pay=='Navarre' else 'Côte basque sud'
    m=re.search(r'\b\d{5} ([^,]+),',p);n=m and m[1].strip()
    if not n:
        q=[a.strip() for a in p.split(',')];i=next((k for k,a in enumerate(q) if re.match(r'(Nouvelle-)?Aquitaine|Occitanie|Midi|France|Pyrénées-Atl|FR$|Francia',a)),0);n=q[i-1] if i>0 else None
    if not n or re.search(r'\d|Park|Parc|Forêt|Rue|Route|Chemin|Pyr',n):n='Côte basque' if la>43.3 and lo<-1.45 else 'Pays basque' if lo<-.95 else 'Vallée d’Aspe' if lo<-.5 else 'Vallée d’Ossau' if lo<-.3 else 'Pyrénées' if la<43.1 else 'Béarn'
    if n=='Izaba':n='Isaba'
    if n in('Laruns','Laruntz'):n='Laruns, vallée d’Ossau'
    return n
def fait(k,v):
    x=O[k];f=f'paysages/{k}.webp'
    if not os.path.exists(f):
        a=None
        for t in('original','large'):
            try:a=ImageOps.exif_transpose(Image.open(io.BytesIO(requests.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{k}/{t}.{x[1]}',timeout=90).content))).convert('RGB');break
            except Exception:pass
        if a is None:return None
        w,h=a.size;cx=v[1]/100
        if w/h>1.15:l=int(h*1.15);g=int((w-l)*cx);a=a.crop((g,0,g+l,h))
        s=1500/a.height
        if s<1:a=a.resize((round(a.width*s),1500),Image.LANCZOS)
        a.save(f,quality=78,method=6)
    au=re.sub(r'^\(c\)\s*','',x[2]);au=re.split(r', some rights| \(CC|, no rights|, uploaded',au)[0].strip()
    if au.startswith('no rights'):au=''
    return {'f':f'{k}.webp','s':[{'h':'hiver','p':'printemps','e':'ete','a':'automne'}[c] for c in v[0]],'l':v[3] if len(v)>3 and v[3] is not None else lieu(x),'c':v[4] if len(v)>4 else CL.get(k,'f'),'q':au,'k':x[3],'o':x[4],'x':50,'y':v[2]}
def bete(k,v):
    O[k]=[k,v[2],v[3],v[4],None];r=fait(k,[v[0],50,50,'']);
    if r:r['a']=v[1];r['c']=v[5] if len(v)>5 else GA.get(v[1],'b')
    return r
if __name__=='__main__':
    C={int(k):v for k,v in json.load(open('outils/paysages-choix.json')).items()}
    with T(8) as e:R=[r for r in e.map(lambda kv:fait(*kv),C.items()) if r]
    B={int(k):v for k,v in json.load(open('outils/accueil-betes.json')).items()}
    with T(8) as e:Z=[r for r in e.map(lambda kv:bete(*kv),B.items()) if r]
    # ordre mélangé mais stable : deux jours de suite ne se ressemblent pas
    R.sort(key=lambda r:(r['o']*2654435761)%4294967296)
    # l'hiver commence par une photo de neige le 31/12/2026
    H=[r for r in R if 'hiver' in r['s']];k=next((i for i,r in enumerate(H) if r['f']=='172676324.webp'),0);j=(__import__('datetime').date(2026,12,31)-__import__('datetime').date(1970,1,1)).days%len(H);q=R.index(H[(k-j)%len(H)]);R=R[q:]+R[:q]
    Z.sort(key=lambda r:(int(r['f'][:-5])*2654435761)%4294967296);R+=Z
    json.dump(R,open('donnees/paysages.json','w'),ensure_ascii=False,separators=(',',':'))
    for f in os.listdir('paysages'):
        if f not in {r['f'] for r in R}:os.remove('paysages/'+f)
    import collections;print(len(R),collections.Counter(s for r in R for s in r['s']),sum(os.path.getsize('paysages/'+r['f']) for r in R)/1e6,'Mo')
    for r in R:print(r['f'],r['s'],r['l'],'|',r['q'],r['k'])
