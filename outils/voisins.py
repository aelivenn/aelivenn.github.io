"""Espèces absentes des relevés du 64 mais confirmées à moins de 30 km (Landes, Gers, Hautes-Pyrénées, Gipuzkoa, Navarre, Aragon)."""
import json,requests,time,collections
K=json.load(open('donnees/catalogue.json'));P={r[0]:r for r in K['e']}
S=requests.Session();S.headers['User-Agent']='AelivennApp/0.1 (carnet nature gratuit)';V={}
for g in K['g']:
    pg=1
    while 1:
        d=S.get('https://api.inaturalist.org/v1/observations/species_counts',params=dict(swlat=42.53,swlng=-2.1,nelat=43.85,nelng=.35,quality_grade='research',iconic_taxa=g,captive='false',per_page=500,page=pg),timeout=60).json();time.sleep(2)
        for x in d['results']:
            i=x['taxon']['id']
            if i in P and not P[i][6] and x['count']>=2:V[i]=x['count']
        if pg*500>=d['total_results']:break
        pg+=1
json.dump(V,open('outils/voisins.json','w'));print(len(V),collections.Counter(K['g'][P[i][3]] for i in V))
for g in('Aves','Mammalia','Reptilia','Amphibia'):print(g,', '.join(f'{P[i][2] or P[i][1]} {n}' for i,n in V.items() if K['g'][P[i][3]]==g))
