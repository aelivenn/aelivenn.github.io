import json
from concurrent.futures import ThreadPoolExecutor as T
s=open('eau2.py').read().split("F=[k for k in")[0];exec(s)
na={r[0]:r for r in C['e']+M['e']};ids=[int(i) for i in D['f'] if int(i) in na]
def mk(i):
    for e in range(4):
        try:x=json.load(u.urlopen('https://api.gbif.org/v1/species/match?'+q.urlencode({'name':na[i][1],'kingdom':'Animalia','strict':'true'}),timeout=30));return i,x.get('speciesKey') or x.get('usageKey') if x.get('rank')=='SPECIES' else None
        except Exception:time.sleep(2)
    return i,None
K={}
for i,k in T(5).map(mk,ids):
    if k:K[k]=i
print(len(K));res=json.load(open('eau2.json'));o={}
def cpt(**k):
    r={};L=list(K)
    for a in range(0,len(L),50):
        for b in g(limit=0,taxonKey=L[a:a+50],facet='speciesKey',facetLimit=200,occurrenceStatus='PRESENT',basisOfRecord=['HUMAN_OBSERVATION','OBSERVATION','OCCURRENCE','MACHINE_OBSERVATION'],**k)['facets'][0]['counts']:
            i=K.get(int(b['name']))
            if i:r[i]=r.get(i,0)+b['count']
    return r
t=cpt(gadmGid='FRA.10.11_1');m=cpt(geometry=MER);fr=cpt(country='FR')
res['f']={i:[t.get(i,0)+m.get(i,0),fr.get(i,0)] for i in ids if t.get(i) or m.get(i) or fr.get(i)}
print('64:',sum(v[0]>0 for v in res['f'].values()),'France:',sum(v[1]>0 for v in res['f'].values()));print([(na[i][2],v[0]) for i,v in sorted(res['f'].items(),key=lambda x:-x[1][0])[:70]]);print('avant ici mais plus 64:',[na[int(i)][2] for i in D['n'] if not res['f'].get(int(i),[0])[0] and int(i) in na])
json.dump(res,open('eau2.json','w'))
