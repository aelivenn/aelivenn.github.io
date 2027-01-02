# Monde entier : total et douze mois depuis 2010, pour chaque espèce de l'appli ; et la France pour celles que le grand compte n'a pas vues
import json,subprocess,time,os,urllib.parse as q
from concurrent.futures import ThreadPoolExecutor as T
S=json.load(open('sur.json'));F=json.load(open('m-fr.json'));fr={str(r[0]) for r in json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'))['e']}
O=json.load(open('mondial.json')) if os.path.exists('mondial.json') else {}
L=['f:%d'%k for k in sorted({S[i] for i in fr if S[i] and str(S[i]) not in F})]+['m:%d'%k for k in dict.fromkeys(k for i,k in S.items() if k and i not in fr)]+['m:%d'%k for k in dict.fromkeys(S[i] for i in S if S[i] and i in fr)];L=[x for x in dict.fromkeys(L) if x not in O];print(len(L),flush=True)
def un(x):
    z,k=x.split(':')
    for t in range(9):
        r=subprocess.run(['curl','-s','-m','40','https://api.gbif.org/v1/occurrence/search?'+q.urlencode({**dict(taxonKey=k,hasGeospatialIssue='false',occurrenceStatus='PRESENT',year='2010,2027',limit=0,facet='month',facetLimit=12),**({'country':'FR'} if z=='f' else {})})],capture_output=True)
        try:
            d=json.loads(r.stdout);v=[d['count']]+[0]*12
            for c in (d['facets'] or [{'counts':[]}])[0]['counts']:v[int(c['name'])]=c['count']
            return x,v
        except Exception:time.sleep(1.5*(1+t))
    return x,None
with T(8) as p:
    for j,(x,v) in enumerate(p.map(un,L)):
        if v:O[x]=v
        if j%500==0:json.dump(O,open('mondial.json','w'));print(j,flush=True)
json.dump(O,open('mondial.json','w'));print('FINI',len(O),flush=True)
