# Pyrénées-Atlantiques, espèces peu notées : total et mois sans répétition (même jour, même lieu à 100 m, même base)
import json,subprocess,time,os,urllib.parse as q
from concurrent.futures import ThreadPoolExecutor as T
D=json.load(open('m-64.json'));U=json.load(open('/home/claude/aelivenn.github.io/donnees/uniques.json'));CH=json.load(open('chauves.json'))
L=[k for k,v in D.items() if k not in CH and k not in U and 1<v[0]<=900]
O=json.load(open('seuls.json')) if os.path.exists('seuls.json') else {};L=[k for k in L if k not in O];print(len(L),flush=True)
def g(k,o):
    for t in range(10):
        r=subprocess.run(['curl','-s','-m','20','https://api.gbif.org/v1/occurrence/search?'+q.urlencode(dict(taxonKey=k,gadmGid='FRA.10.11_1',hasGeospatialIssue='false',occurrenceStatus='PRESENT',year='2010,2027',limit=100,offset=o))],capture_output=True)
        try:return json.loads(r.stdout)
        except Exception:time.sleep(1+t)
def un(k):
    S=[set() for _ in range(13)];o=0
    while 1:
        d=g(k,o)
        if not d:return k,None
        for r in d['results']:
            c=((r.get('eventDate') or '')[:10],round(r['decimalLatitude'],3) if 'decimalLatitude' in r else r['key'],round(r['decimalLongitude'],3) if 'decimalLongitude' in r else 0,r['datasetKey']);S[0].add(c)
            if r.get('month'):S[r['month']].add(c)
        o+=100
        if d['endOfRecords']:return k,[len(x) for x in S]
with T(8) as p:
    for j,(k,v) in enumerate(p.map(un,L)):
        if v:O[k]=v
        if j%300==0:json.dump(O,open('seuls.json','w'));print(j,flush=True)
json.dump(O,open('seuls.json','w'));print('FINI',len(O),flush=True)
