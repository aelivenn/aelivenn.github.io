"""Fabrique donnees/traces.json depuis outils/traces-choix.json (photos de traces choisies à l'œil).
e : espèce -> photos ; n : fiche courte des espèces absentes du catalogue de France [latin, français, groupe, 1 France ou 2 monde, 1 si une fiche existe]."""
import json,re,collections,urllib.request,os
K=json.load(open('donnees/catalogue.json'));M={e[0]:e for e in json.load(open('donnees/monde.json'))['e']};F={e[0] for e in K['e']};R=collections.defaultdict(list);n=collections.Counter();vu=set()
T=json.load(open('outils/traces-choix.json'))
for i,c,p in T:
    if p[3] not in K['k'] or p[0] in vu:continue
    vu.add(p[0]);a=re.sub(r'^\(c\)\s*','',p[2]);a=re.split(r', some rights| \(CC|, no rights|, uploaded',a)[0].strip()
    if a.startswith('no rights'):a='domaine public'
    R[i].append([c,p[0],p[1],a,K['k'].index(p[3])]);n[c]+=1
H=[i for i in R if i not in F];N={};C='outils/traces-hors.json';J=json.load(open(C)) if os.path.exists(C) else {}
D=[i for i in H if str(i) not in J]
def g(u):return json.load(urllib.request.urlopen(urllib.request.Request('https://api.inaturalist.org/v1/'+u,headers={'User-Agent':'Aelivenn/1.0'}),timeout=60))['results']
import time
for k in range(0,len(D),30):
    L=D[k:k+30];s=','.join(map(str,L));fr={x['taxon']['id'] for x in g(f'observations/species_counts?place_id=6753&quality_grade=research&per_page=500&taxon_id={s}')};time.sleep(1.1)
    for t in g(f'taxa/{s}?locale=fr'):J[str(t['id'])]=[t['name'],t.get('preferred_common_name') or 0,t.get('iconic_taxon_name') or 'Animalia',1 if t['id'] in fr else 2]
    time.sleep(1.1)
json.dump(J,open(C,'w'),ensure_ascii=False,separators=(',',':'))
for i in H:
    if str(i) in J:x=J[str(i)];m=M.get(i);N[i]=[x[0],(m and m[2]) or x[1],x[2],x[3],1 if m else 0]
    else:R.pop(i)
json.dump({'e':R,'n':N},open('donnees/traces.json','w'),ensure_ascii=False,separators=(',',':'));print(len(R),'espèces dont',len(N),'hors catalogue',dict(n),collections.Counter(x[3] for x in N.values()))
