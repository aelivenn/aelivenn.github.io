# Clé GBIF de chaque espèce du catalogue et du monde
import json,urllib.request as u,urllib.parse as q,os,sys
from concurrent.futures import ThreadPoolExecutor as T
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));M=json.load(open(A+'monde.json'));KG={'Plantae':'Plantae','Fungi':'Fungi','Protozoa':'Protozoa','Chromista':'Chromista'}
L=[(r[0],r[1],KG.get(C['g'][r[3]],'Animalia')) for r in C['e']]+[(r[0],r[1],KG.get(C['g'][r[3]],'Animalia')) for r in M['e']]
O=json.load(open('cles.json')) if os.path.exists('cles.json') else {}
def f(x):
    i,n,k=x
    for t in range(4):
        try:
            d=json.load(u.urlopen('https://api.gbif.org/v1/species/match?'+q.urlencode(dict(name=n,kingdom=k)),timeout=30));return i,[d.get('speciesKey') or d.get('usageKey'),d.get('matchType'),d.get('species')]
        except Exception as e:
            import time;time.sleep(2*(t+1))
    return i,None
R=[x for x in L if str(x[0]) not in O];print(len(L),len(R),flush=True)
with T(10) as p:
    for n,(i,v) in enumerate(p.map(f,R)):
        if v:O[str(i)]=v
        if n%2000==0:json.dump(O,open('cles.json','w'));print(n,flush=True)
json.dump(O,open('cles.json','w'));print('FINI',len(O),sum(v[1]!='EXACT' for v in O.values()))
