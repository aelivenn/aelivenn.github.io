# Ordres d'insectes et autres groupes oubliés par mois.py
import json
s=open('mois.py').read();i=s.index("for nom,z in");exec(s[:i])
K=[[788],[1460],[1224],[1501],[7612838],[786],[1451],[1000],[1228],[1366],[584],[1004],[1187],[1227]]
for nom,z in(('64',dict(gadmGid='FRA.10.11_1')),('fr',dict(country='FR'))):
    R=json.load(open(f'm-{nom}.json'));a=len(R)
    for m in range(0,13):
        for o in range(0,10000,1000):
            c=g({**B,**z,'taxonKey':[k[0] for k in K],**({'month':m} if m else {}),'facetOffset':o})['facets'];l=c[0]['counts'] if c else []
            for x in l:R.setdefault(x['name'],[0]*13)[m]=x['count']
            if len(l)<1000:break
    json.dump(R,open(f'm-{nom}.json','w'));print(nom,a,len(R),flush=True)
