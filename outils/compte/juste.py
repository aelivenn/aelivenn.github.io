# Pour les noms que GBIF ne reconnaît pas sûrement : la clé trouvée par les observations d'iNaturalist elles-mêmes (elles portent le numéro d'espèce).
import json,subprocess,time,collections,os,urllib.parse as q
from concurrent.futures import ThreadPoolExecutor as T
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));M=json.load(open(A+'monde.json'));K=json.load(open('cles.json'));F=json.load(open('m-fr.json'))
n=collections.Counter(str(v[0]) for v in K.values() if v[1] in('EXACT','FUZZY'))
fr={r[0] for r in C['e']};L=[r[0] for r in C['e']+M['e'] if K[str(r[0])][1]!='EXACT' or n[str(K[str(r[0])][0])]>1 or r[0] in fr and str(K[str(r[0])][0]) not in F]
O=json.load(open('juste.json')) if os.path.exists('juste.json') else {};L=[i for i in L if str(i) not in O];print(len(L),flush=True)
def g(i):
    for t in range(8):
        r=subprocess.run(['curl','-s','-m','40',f'https://api.gbif.org/v1/occurrence/search?datasetKey=50c9509d-22c7-4a22-a47d-8c48425ef4a7&taxonId={i}&limit=0&facet=speciesKey&facetLimit=3'],capture_output=True)
        try:d=json.loads(r.stdout);return i,[d['count'],[[int(x['name']),x['count']] for f in d['facets'] for x in f['counts']]]
        except Exception:time.sleep(1+t)
    return i,None
with T(8) as p:
    for j,(i,v) in enumerate(p.map(g,L)):
        if v:O[str(i)]=v
        if j%200==0:json.dump(O,open('juste.json','w'));print(j,flush=True)
json.dump(O,open('juste.json','w'));print('FINI',len(O),flush=True)
