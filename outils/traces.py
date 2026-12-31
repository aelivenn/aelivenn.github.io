"""Fabrique donnees/traces.json depuis outils/traces-choix.json (photos de traces choisies à l'œil)."""
import json,re,collections
K=json.load(open('donnees/catalogue.json'));E=json.load(open('donnees/groupes.json'))['e'];R=collections.defaultdict(list);n=collections.Counter()
for i,c,p in json.load(open('outils/traces-choix.json')):
    if str(i) not in E or p[3] not in K['k']:continue
    a=re.sub(r'^\(c\)\s*','',p[2]);a=re.split(r', some rights| \(CC|, no rights|, uploaded',a)[0].strip()
    if a.startswith('no rights'):a='domaine public'
    R[i].append([c,p[0],p[1],a,K['k'].index(p[3])]);n[c]+=1
json.dump(R,open('donnees/traces.json','w'),ensure_ascii=False,separators=(',',':'));print(len(R),'espèces',dict(n))
