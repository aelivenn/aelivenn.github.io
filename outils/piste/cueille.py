import json,time
from compte import g
from classes import K
L='cc0,cc-by,cc-by-nc,cc-by-sa,cc-by-nc-sa';O=[];vu=set()
for c,T in K.items():
    n0=len(O)
    for t in T:
        r=[x for x in g('taxa',q=t,per_page=10,is_active='true')['results'] if x['name']==t]
        if not r:print('absent',t);continue
        i=r[0]['id'];cap=900 if len(T)==1 else 450 if len(T)==2 else 260
        n=0
        for place in (97391,None):
            bas=None
            while n<cap:
                q=dict(taxon_id=i,term_id=22,term_value_id=26,photo_license=L,per_page=200,order_by='id',order='desc',quality_grade='research,casual' if t in('Canis familiaris','Felis catus','Bos taurus','Ovis aries','Capra hircus','Equus caballus','Equus asinus') else 'research')
                if place:q['place_id']=place
                if bas:q['id_below']=bas
                R=g('observations',**q)['results'];time.sleep(.7)
                if not R:break
                bas=R[-1]['id']
                for o in R:
                    if o['id'] in vu:continue
                    if any(a['controlled_attribute_id']==22 and a['controlled_value_id']!=26 for a in o['annotations']):continue
                    P=[p for p in o['photos'] if p.get('license_code') and 'nd' not in p['license_code']]
                    if not P:continue
                    vu.add(o['id']);n+=1;O.append(dict(c=c,t=o['taxon']['name'],o=o['id'],u=o['user']['id'],g=o['quality_grade'],loc=o.get('location'),eu=bool(place),p=[[p['id'],p['url'].rsplit('.',1)[1].split('?')[0],p['license_code']] for p in P[:3]]))
                    if n>=cap:break
    print(c,len(O)-n0,flush=True);json.dump(O,open('obs.json','w'))
