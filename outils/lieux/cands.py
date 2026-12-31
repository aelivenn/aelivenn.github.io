# meilleures photos de constructions (nid, terrier, toile…) par espèce
import json,urllib.request as u,urllib.parse as q,time,os,sys
LIC='cc-by,cc-by-nc,cc0,cc-by-sa,cc-by-nc-sa'
def g(p,**k):
    for e in range(6):
        try:
            time.sleep(1.05);return json.load(u.urlopen(u.Request('https://api.inaturalist.org/v1/'+p+'?'+q.urlencode(k),headers={'User-Agent':'Aelivenn/1.0'}),timeout=60))
        except Exception as x:time.sleep(5*(e+1))
F='lieu/cands.jsonl';vu=set(json.loads(l)[0] for l in open(F)) if os.path.exists(F) else set()
L=[i for i in json.load(open(sys.argv[1])) if i not in vu];f=open(F,'a');print(len(L),flush=True)
for n,i in enumerate(L):
    r=g('observations',taxon_id=i,term_id=22,term_value_id=35,photo_license=LIC,per_page=20,order_by='votes',locale='fr')
    if not r:continue
    O=sorted(r['results'],key=lambda o:(-(o['quality_grade']=='research'),-(o.get('faves_count') or 0)));P=[]
    for o in O:
        t=(o.get('description') or '')+' '.join(o.get('tags') or [])
        if any(w in t.lower() for w in('dead','mort ','muert','roadkill','carcass')):continue
        if any(a.get('controlled_attribute_id')==17 and a.get('controlled_value_id')==19 for a in o.get('annotations') or[]):continue
        for p in o['photos'][:3]:
            if p.get('license_code') and len(P)<14:P.append([p['id'],p['url'].rsplit('.',1)[-1].split('?')[0],p.get('attribution') or '',p['license_code'],o['id'],o.get('faves_count') or 0])
    f.write(json.dumps([i,P],ensure_ascii=False)+'\n');f.flush()
    if n%100==0:print(n,flush=True)
print('fini',flush=True)
