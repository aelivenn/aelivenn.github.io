# Les photos choisies par la communauté pour chaque espèce (12 au plus), 30 espèces par demande
import json,urllib.request as u,re,time,os
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));M=json.load(open(A+'monde.json'))
ids=[r[0] for r in sorted(C['e'],key=lambda r:-(r[6]*1000+r[5]))]+[r[0] for r in sorted(M['e'],key=lambda r:-r[5])]
O=json.load(open('gal.json')) if os.path.exists('gal.json') else {};R=[i for i in ids if str(i) not in O];print(len(ids),len(R),flush=True)
OK={'cc0','cc-by','cc-by-nc','cc-by-sa','cc-by-nc-sa'}
for k in range(0,len(R),30):
    l=R[k:k+30]
    for t in range(6):
        try:d=json.load(u.urlopen(u.Request('https://api.inaturalist.org/v1/taxa/'+','.join(map(str,l)),headers={'User-Agent':'aelivenn carnet nature'}),timeout=60));break
        except Exception as e:print('!',e,flush=True);time.sleep(10*(t+1));d={'results':[]}
    for t in d['results']:
        v=[];vus=set()
        for p in [t.get('default_photo')]+[x['photo'] for x in t.get('taxon_photos',[])]:
            if not p or p['id'] in vus or p.get('license_code') not in OK or p.get('flags'):continue
            m=re.search(r'photos/(\d+)/\w+\.(\w+)',p.get('url') or '');
            if not m or 'inaturalist-open-data' not in p['url']:continue
            vus.add(p['id']);s=p.get('original_dimensions') or {};v.append([p['id'],m[2],p.get('attribution_name') or re.sub(r'^\(c\)\s*|,.*$','',p.get('attribution') or ''),p['license_code'],s.get('width') or 0,s.get('height') or 0])
        O[str(t['id'])]=v
    if k%900==0:json.dump(O,open('gal.json','w'),ensure_ascii=False);print(k,len(O),flush=True)
    time.sleep(1.05)
json.dump(O,open('gal.json','w'),ensure_ascii=False);print('FINI',len(O))
