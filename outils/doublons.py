# Combien d'observations distinctes (jour, lieu à 100 m, jeu de données) dans les Pyrénées-Atlantiques, pour les espèces qui en ont plus de 300.
import json,time,urllib.request as u,urllib.parse as q,os
from concurrent.futures import ThreadPoolExecutor as T
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));E=C['e']
def g(p,**k):
    for e in range(7):
        try:return json.load(u.urlopen('https://api.gbif.org/v1/'+p+'?'+q.urlencode(k),timeout=90))
        except Exception as x:time.sleep(3*(e+1))
B=dict(occurrenceStatus='PRESENT',hasGeospatialIssue='false',gadmGid='FRA.10.11_1',year='2010,*')
N={};o=0
while 1:
    d=g('occurrence/search',**B,limit=0,facet='speciesKey',facetLimit=1000,facetOffset=o);l=d['facets'][0]['counts'] if d['facets'] else []
    for c in l:N[int(c['name'])]=c['count']
    if len(l)<1000 or l[-1]['count']<300:break
    o+=1000
G=[k for k,n in N.items() if n>300];print(len(N),len(G),sum(N[k] for k in G),flush=True)
F='/home/claude/travail/doublons.json';R=json.load(open(F)) if os.path.exists(F) else {}
def un(k):
    if str(k) in R:return
    S=set();n=0;o=0;nom=None
    while 1:
        d=g('occurrence/search',**B,taxonKey=k,limit=300,offset=o)
        if not d:return
        for r in d['results']:
            nom=r.get('species')
            if 'decimalLatitude' in r:S.add(((r.get('eventDate') or '')[:10],round(r['decimalLatitude'],3),round(r['decimalLongitude'],3),r['datasetKey']));n+=1
        o+=300
        if d['endOfRecords'] or o>=60000:break
    R[str(k)]=[nom,d['count'],n,len(S)]
import sys
if 'chauves' in sys.argv:
    G=[int(c['name']) for c in g('occurrence/search',**B,taxonKey=734,limit=0,facet='speciesKey',facetLimit=100)['facets'][0]['counts']]
G.sort(key=lambda k:N.get(k,0))
with T(4) as X:
    for i,_ in enumerate(X.map(un,G)):
        if i%10==0:json.dump(R,open(F,'w'));print(i,len(G),flush=True)
json.dump(R,open(F,'w'));print('fini')
