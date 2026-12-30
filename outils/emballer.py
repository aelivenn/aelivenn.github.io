"""Assemble le catalogue compact lu par l'appli."""
import json,re,os
C='/home/claude/travail/cat/'
fr=json.load(open(C+'france.json')); pb=json.load(open(C+'pyrenees-atlantiques.json')); A=json.load(open(C+'ancetres.json'))
M64=json.load(open(C+'mois-64.json')); MF=json.load(open(C+'mois-fr.json')) if os.path.exists(C+'mois-fr.json') else {}
G=['Aves','Mammalia','Reptilia','Amphibia','Actinopterygii','Mollusca','Arachnida','Insecta','Plantae','Fungi','Chromista','Protozoa','Animalia']
K=['cc0','cc-by','cc-by-sa','cc-by-nc','cc-by-nc-sa']
masque=lambda m:sum(1<<i for i,x in enumerate(m) if x) if m else 0
retir=set(json.load(open('donnees/photos-retirees.json'))) if os.path.exists('donnees/photos-retirees.json') else set()
L=[];anc={}
for i in {**fr,**pb}:
    t=fr.get(i) or pb[i]
    if t['r']!='species': continue
    ch=[];
    for a in t['a'][:-1]:
        x=A.get(str(a))
        if x and x[0] in('phylum','class','order','family'): ch.append(a); anc[a]=[x[0][0],x[1],x[2]]
    p=t['p']; ph=0
    if p[0] and p[3] in K and p[0] not in retir and 'inaturalist-open-data' in (p[1] or ''):
        e=p[1].rsplit('.',1)[-1]; au=re.sub(r'^\(c\)\s*','',(p[2] or ''));au=re.split(r', some rights| \(CC|, no rights|, uploaded',au)[0].strip() or 'auteur non précisé'
        if au.startswith('no rights'): au='domaine public'
        ph=[p[0],e,au,K.index(p[3])]
    L.append([int(i),t['l'],t['f'] or 0,G.index(t['g']),ch,fr.get(i,{}).get('n',0),pb.get(i,{}).get('n',0),masque(M64.get(i)),masque(MF.get(i)),ph])
L.sort(key=lambda r:-r[5])
json.dump({'maj':'2026-12-30','g':G,'k':K,'a':anc,'e':L},open('donnees/catalogue.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(L),os.path.getsize('donnees/catalogue.json')/1e6,'Mo', sum(1 for r in L if r[9]))
