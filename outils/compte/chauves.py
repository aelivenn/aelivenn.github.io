# Chauves-souris du département, sans doublon : même jour, même lieu (100 m), même base, même espèce = une fois. Découpé pour ne jamais dépasser 10 000 (limite de GBIF).
import json,subprocess,time,collections,urllib.parse as q
from concurrent.futures import ThreadPoolExecutor as T
B=dict(taxonKey=734,gadmGid='FRA.10.11_1',hasGeospatialIssue='false',occurrenceStatus='PRESENT')
def g(k):
    for t in range(12):
        r=subprocess.run(['curl','-s','-m','20','https://api.gbif.org/v1/occurrence/search?'+q.urlencode({**B,**k})],capture_output=True)
        try:return json.loads(r.stdout)
        except Exception:time.sleep(1+t)
    raise SystemExit(f'perdu {k}')
def facette(k,f):return [(x['name'],x['count']) for x in g({**k,'limit':0,'facet':f,'facetLimit':200,'facetMincount':1})['facets'][0]['counts']]
parts=[]
for m,n in facette({'year':'2010,2027'},'month'):
    k={'year':'2010,2027','month':m}
    if n<9900:parts.append((k,n));continue
    for s,c in facette(k,'speciesKey'):
        if c<9900:parts.append(({**k,'taxonKey':s},c))
        else:raise SystemExit('trop gros')
print(len(parts),sum(n for _,n in parts),flush=True)
S=collections.defaultdict(lambda:[set() for _ in range(13)])
J=[{**k,'limit':40,'offset':o} for k,n in parts for o in range(0,n,40)];print(len(J),flush=True)
with T(8) as ex:
    for i,d in enumerate(ex.map(g,J)):
        for r in d['results']:
            if r.get('speciesKey'):
                c=(r.get('eventDate','')[:10],round(r['decimalLatitude'],3) if 'decimalLatitude' in r else None,round(r['decimalLongitude'],3) if 'decimalLongitude' in r else None,r['datasetKey'])
                S[str(r['speciesKey'])][0].add(c)
                if r.get('month'):S[str(r['speciesKey'])][r['month']].add(c)
        if i%100==0:print(i,len(S),flush=True)
json.dump({k:[len(x) for x in v] for k,v in S.items()},open('chauves.json','w'));print('FINI',flush=True)
