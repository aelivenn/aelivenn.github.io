# Nombre d'observations par espèce et par mois depuis 2010, toutes bases réunies (GBIF)
import json,urllib.request as u,urllib.parse as q,os,time
def g(k):
    for t in range(8):
        try:return json.load(u.urlopen('https://api.gbif.org/v1/occurrence/search?'+q.urlencode(k,doseq=True),timeout=120))
        except Exception as e:print('!',str(e)[:80],flush=True);time.sleep(5*(t+1))
    raise SystemExit('bloqué')
B=dict(hasGeospatialIssue='false',occurrenceStatus='PRESENT',year='2010,2027',limit=0,facet='speciesKey',facetLimit=1000,facetMincount=1)
K=[[44],[1470],[797],[811],[1457],[809],[1458,789,1003,787,1225,1450,800,814,1459],[220],[196],[194,7228684,245,282,228],[35,9,13,36,106,7819616],[34],[95],[52],[367],[229,361,360,10713444,42,43,50,105,7,4]]
for nom,z in(('64',dict(gadmGid='FRA.10.11_1')),('fr',dict(country='FR'))):
    if os.path.exists(f'm-{nom}.json'):continue
    R={}
    for m in range(0,13):
        for k in K:
            o=0
            while o<=10000:
                c=g({**B,**z,'taxonKey':k,**({'month':m} if m else {}),'facetOffset':o})['facets'];l=c[0]['counts'] if c else []
                for x in l:R.setdefault(x['name'],[0]*13)[m]=x['count']
                o+=1000
                if len(l)<1000:break
            else:print('débordé',k)
        print(nom,m,o,len(R),flush=True)
    json.dump(R,open(f'm-{nom}.json','w'))
print('FINI')
