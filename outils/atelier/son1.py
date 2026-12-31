import json,urllib.request,urllib.parse,time
A='/home/claude/aelivenn.github.io/'
def g(u):
    for e in range(4):
        try:return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Aelivenn/1.0'}),timeout=60))
        except Exception as x:time.sleep(3*(e+1))
    return {}
C=json.load(open(A+'donnees/catalogue.json'));E=json.load(open(A+'donnees/groupes.json'))['e'];S={x[0] for x in json.load(open(A+'donnees/jeux.json'))['sons']}
L=[r for r in C['e'] if str(r[0]) in E and C['g'][r[3]] in('Aves','Mammalia','Amphibia','Reptilia') and (r[0] not in S)];print(len(L),flush=True)
KEY={'b7ec1bf8-819b-11e2-bad2-00145eb45e9a':'Tierstimmenarchiv, Museum für Naturkunde Berlin','b1047888-ae52-4179-9dd5-5448ea342a24':'xeno-canto','50c9509d-22c7-4a22-a47d-8c48425ef4a7':'iNaturalist','8a863029-f435-446a-821e-275f4f641165':'Observation.org','f1c4df18-12d6-40cb-ab51-5bb0d7f08d6e':'eBiodiversity, Estonie'}
R={}
for r in L:
    k=g('https://api.gbif.org/v1/species/match?name='+urllib.parse.quote(r[1])).get('usageKey');l=[]
    if k:
        for ds in KEY:
            d=g(f'https://api.gbif.org/v1/occurrence/search?taxonKey={k}&mediaType=Sound&datasetKey={ds}&limit=20')
            for o in d.get('results',[]):
                for m in o.get('media',[]):
                    if m.get('type')=='Sound' and m.get('identifier'):l.append({'u':m['identifier'],'q':m.get('creator') or m.get('rightsHolder') or o.get('recordedBy') or '','k':m.get('license') or o.get('license'),'s':KEY[ds],'o':o.get('references') or m.get('references'),'c':o.get('behavior') or '','n':(o.get('occurrenceRemarks') or '')[:120],'ds':o.get('issues') and 0})
    R[r[0]]={'l':r[1],'f':r[2],'g':C['g'][r[3]],'s':l};print(r[2] or r[1],len(l),flush=True)
json.dump(R,open(A+'../travail/verif/sons1.json','w'),ensure_ascii=False)
