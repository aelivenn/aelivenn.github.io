import json,urllib.request as u,urllib.parse as q,time,collections
def g(p,**k):
    for e in range(5):
        try:
            time.sleep(1.1);return json.load(u.urlopen(u.Request('https://api.inaturalist.org/v1/'+p+'?'+q.urlencode(k),headers={'User-Agent':'Aelivenn/1.0'}),timeout=60))
        except Exception as x:print(x);time.sleep(5*(e+1))
LIC='cc-by,cc-by-nc,cc0,cc-by-sa,cc-by-nc-sa';o={}
for n,t in dict(oiseaux=3,mamm=40151,rept=26036,amph=20978,arach=47119,insectes=47158,poissons=47178,moll=47115,crust=85493).items():
    p=1
    while 1:
        r=g('observations/species_counts',taxon_id=t,term_id=22,term_value_id=35,photo_license=LIC,per_page=500,page=p)
        for x in r['results']:o[x['taxon']['id']]=[x['count'],x['taxon']['name'],x['taxon']['ancestor_ids'],n,x['taxon'].get('rank')]
        if p*500>=r['total_results']:break
        p+=1
json.dump(o,open('lieu/construit.json','w'))
C=json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'));loc={r[0]:r for r in C['e'] if r[6]}
print(len(o),collections.Counter(v[3] for v in o.values()),collections.Counter(v[3] for k,v in o.items() if k in loc))
