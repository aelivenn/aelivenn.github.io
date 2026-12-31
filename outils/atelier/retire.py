# Retire des fiches les photos jugées laides : à l'œil d'abord, puis par ressemblance. Les traces (plume, empreinte…) ont un seuil plus souple.
import json,sys,glob,numpy as np;sys.path.insert(0,'/home/claude/travail/beau')
from app1 import *
R='/home/claude/aelivenn.github.io/donnees/';K,E=charge();m,M=modele(K,E);p={k[0]:float(v) for k,v in zip(K,M.predict_proba(E-m)[:,1])};Y=etiq();IND={'plume','crotte','empreinte','œuf','construction','trace','nid','terrier','pelote','reste','mue','exuvie','cocon'}
ret=set(json.load(open(R+'photos-retirees.json')));n0=len(ret);reste={};pauvres=[];cats={}
for f in glob.glob(R+'fiches/[0-9]*.json'):
    d=json.load(open(f));G=[]
    for x in d['photos']:
        i=x['i'];cats[x['c']]=cats.get(x['c'],0)+1;q=Y.get(i);b=(q==1) if q is not None else p.get(i,0)>(.6 if x['c'] in IND else .35)
        (ret.add(i) if b else G.append(x))
    if len(G)<len(d['photos']):d['photos']=G;json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
    n=sum(x['c'] not in IND for x in G);reste[d['i']]=n
    if n<4:pauvres.append((d.get('f') or d['l'],n))
print(cats);print('retirées en plus',len(ret)-n0,'fiches pauvres',len(pauvres),pauvres[:30]);json.dump(sorted(ret),open(R+'photos-retirees.json','w'),separators=(',',':'))
