import json,urllib.request as u,urllib.parse as q,time
R='/home/claude/aelivenn.github.io/donnees/';D=json.load(open(R+'eau.json'));C=json.load(open(R+'catalogue.json'));M=json.load(open(R+'monde.json'));N=json.load(open(R+'noms.json'))
P={}
for r in C['e']+M['e']:P[r[1].lower()]=r[0]
for i,l in N.items():
    for n in l.split('|'):P.setdefault(n.lower(),int(i))
def g(**k):
    for e in range(5):
        try:time.sleep(.4);return json.load(u.urlopen('https://api.gbif.org/v1/occurrence/search?'+q.urlencode(k,doseq=True),timeout=90))
        except Exception as x:print(x);time.sleep(4)
MER='POLYGON((-1.79 43.39,-1.7 43.38,-1.6 43.4,-1.55 43.45,-1.5 43.535,-1.62 43.55,-1.79 43.48,-1.79 43.39))'
import re
def noms(**k):
    o={}
    for d in range(0,20000,1000):
        l=g(limit=0,facet='scientificName',facetLimit=1000,facetOffset=d,occurrenceStatus='PRESENT',hasGeospatialIssue='false',basisOfRecord=['HUMAN_OBSERVATION','OBSERVATION','OCCURRENCE','MACHINE_OBSERVATION'],**k)['facets'];l=l[0]['counts'] if l else []
        for c in l:
            m=re.match(r'([A-Z][a-zë-]+) (?:\([A-Z][a-z]+\) )?([a-zë-]+)',c['name'])
            if m and '×' not in c['name']:
                i=P.get((m[1]+' '+m[2]).lower())
                if i:o[i]=o.get(i,0)+c['count']
        if len(l)<1000:break
    return o
def cle(n):return json.load(u.urlopen('https://api.gbif.org/v1/species/match?'+q.urlencode({'name':n})))
F=[k for k in (cle(x).get('usageKey') for x in('Actinopterygii','Elasmobranchii','Petromyzonti','Holocephali')) if k];print(F)
if len(F)<2:F+=[204,121]
an=cle('Anthozoa')['usageKey'];res={}
for nom,tk in(('f',F),('a',[an])):
    t=noms(taxonKey=tk,gadmGid='FRA.10.11_1');m=noms(taxonKey=tk,geometry=MER);fr=noms(taxonKey=tk,country='FR')
    ids=[int(i) for i in D[nom]];d={i:t.get(i,0)+m.get(i,0) for i in ids};res[nom]={i:[d[i],fr.get(i,0)] for i in ids if d[i] or fr.get(i)}
    print(nom,len(ids),'64:',sum(v[0]>0 for v in res[nom].values()),'France:',sum(v[1]>0 for v in res[nom].values()))
    na={r[0]:r[2] or r[1] for r in C['e']+M['e']};print([na.get(i) for i,v in sorted(res[nom].items(),key=lambda x:-x[1][0])[:25]])
json.dump(res,open('eau2.json','w'))
