import json,subprocess,collections
from concurrent.futures import ThreadPoolExecutor as T
D=json.load(open('m-64.json'));S=json.load(open('sur.json'));pris={str(v) for v in S.values()};L=sorted([(v[0],k) for k,v in D.items() if k not in pris],reverse=True);print(len(L),sum(n>=3 for n,_ in L))
def g(x):
    for t in range(6):
        try:
            d=json.loads(subprocess.run(['curl','-s','-m','20',f'https://api.gbif.org/v1/species/{x[1]}'],capture_output=True).stdout);return [x[0],x[1],d.get('canonicalName'),d.get('class') or d.get('phylum'),d.get('order'),d.get('kingdom')]
        except Exception:pass
    return [*x,None,None,None,None]
with T(8) as p:R=list(p.map(g,[x for x in L if x[0]>=3]))
json.dump(R,open('manque.json','w'),ensure_ascii=False);print(collections.Counter(r[3] for r in R).most_common(25))
for c in('Mammalia','Aves','Squamata','Reptilia','Testudines','Amphibia'):print(c,[r[:3] for r in R if r[3]==c][:40])
print([r[:4] for r in R[:60]])
