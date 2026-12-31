# Xeno-canto, via les données ouvertes de GBIF : type de cri écrit par l'auteur, licence, durée. Europe seulement.
import json,urllib.request as u,urllib.parse as q,time,os,re,collections
from concurrent.futures import ThreadPoolExecutor
R='/home/claude/aelivenn.github.io/';C=json.load(open(R+'donnees/catalogue.json'));DS='b1047888-ae52-4179-9dd5-5448ea342a24'
E=[(r[0],r[1],r[2]) for r in C['e'] if C['g'][r[3]]=='Aves'];OUT='xc/meta.jsonl';vu={json.loads(l)['t'] for l in open(OUT)} if os.path.exists(OUT) else set()
def g(p,**k):
    for n in range(4):
        try:return json.load(u.urlopen('https://api.gbif.org/v1/'+p+'?'+q.urlencode(k,doseq=True),timeout=60))
        except Exception:time.sleep(2+3*n)
    return {}
def un(e):
    t,lat,nom=e;m=g('species/match',name=lat,kingdom='Animalia');k=m.get('acceptedUsageKey') or m.get('usageKey');L=[]
    if not k or m.get('matchType')=='HIGHERRANK':return {'t':t,'lat':lat,'l':[],'ko':1}
    o=0;tot=0
    while o<18000:
        r=g('occurrence/search',taxonKey=k,datasetKey=DS,continent='EUROPE',limit=300,offset=o);tot=r.get('count',0)
        for x in r.get('results',[]):
            i=re.search(r'XC(\d+)',x.get('occurrenceID',''))
            if not i or not x.get('behavior'):continue
            for s in x.get('media',[]):
                if s.get('type')=='Sound':
                    L.append([int(i[1]),x['behavior'],s.get('creator') or x.get('recordedBy'),(s.get('license') or '').split('licenses/')[-1].split('publicdomain/')[-1].strip('/'),s.get('description'),x.get('sex'),x.get('lifeStage'),x.get('countryCode')]);break
        o+=300
        if r.get('endOfRecords',True):break
    return {'t':t,'lat':lat,'n':tot,'l':L}
T=[e for e in E if e[0] not in vu];print(len(E),len(T),flush=True)
with ThreadPoolExecutor(12) as X,open(OUT,'a') as O:
    for n,r in enumerate(X.map(un,T)):
        O.write(json.dumps(r,ensure_ascii=False)+'\n');O.flush()
        if n%20==0:print(n,len(T),r['lat'],r.get('n'),time.strftime('%T'),flush=True)
print('fini')
