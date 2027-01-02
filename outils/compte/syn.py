# Derniers noms inconnus de GBIF : on essaie leurs anciens noms (donnés par iNaturalist), et on garde celui qui a le plus d'observations
import json,subprocess,time,urllib.parse as q
from concurrent.futures import ThreadPoolExecutor as T
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));M=json.load(open(A+'monde.json'));K=json.load(open('cles.json'));J=json.load(open('juste.json'));G=C['g']
N={str(r[0]):r for r in C['e']+M['e']};L=[i for i,k in K.items() if k[1]=='HIGHERRANK' and not (J.get(i) or [0,[]])[1]]
def g(u):
    for t in range(8):
        r=subprocess.run(['curl','-s','-m','30',u],capture_output=True)
        try:return json.loads(r.stdout)
        except Exception:time.sleep(2+t)
S={}
for o in range(0,len(L),30):
    d=g('https://api.inaturalist.org/v1/taxa?all_names=true&per_page=30&taxon_id_exact=1&id='+','.join(L[o:o+30])) or {'results':[]}
    for t in d['results']:S[str(t['id'])]=sorted({n['name'] for n in t.get('names',[]) if n.get('locale')=='sci'}-{t['name']})
    time.sleep(.7)
print(len(L),len(S),sum(bool(v) for v in S.values()),flush=True)
def un(i):
    r=N[i];kd={'Plantae':'Plantae','Fungi':'Fungi','Protozoa':'Protozoa','Chromista':'Chromista'}.get(G[r[3]],'Animalia');O={}
    d=g('https://api.gbif.org/v1/species/match?'+q.urlencode(dict(name=r[1],kingdom=kd,verbose='true'))) or {}
    for a in d.get('alternatives',[]):
        if a.get('canonicalName')==r[1] and a.get('matchType')=='EXACT' and a.get('speciesKey'):O[a['speciesKey']]=a.get('species')
    for n in S.get(i,[]):
        if n.count(' ')!=1:continue
        d=g('https://api.gbif.org/v1/species/match?'+q.urlencode(dict(name=n,kingdom=kd))) or {}
        if d.get('matchType')=='EXACT' and d.get('speciesKey'):O[d['speciesKey']]=d.get('species')
    R=[[k,n,(g(f'https://api.gbif.org/v1/occurrence/search?taxonKey={k}&limit=0') or {}).get('count',0)] for k,n in O.items()]
    return i,sorted(R,key=lambda x:-x[2])
with T(8) as p:R=dict(p.map(un,L))
json.dump(R,open('syn.json','w'));print('FINI',len(R),sum(bool(v) for v in R.values()),flush=True)
for i in L[:25]:print(N[i][1],N[i][5],R[i][:3])
