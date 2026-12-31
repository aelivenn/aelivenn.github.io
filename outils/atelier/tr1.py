"""Récolte des traces : pour chaque sorte de trace, les espèces les plus documentées (France, Europe, monde), puis leurs photos libres les mieux notées."""
import json,time,threading,requests,os,concurrent.futures as cf
S=requests.Session();S.headers['User-Agent']='AelivennApp/0.1 (carnet nature gratuit)';V=threading.Lock();T=[0]
def g(u,**p):
    for k in range(7):
        with V:
            d=T[0]+1.05-time.time()
            if d>0:time.sleep(d)
            T[0]=time.time()
        try:
            r=S.get('https://api.inaturalist.org/v1/'+u,params=p,timeout=90)
            if r.status_code==200:return r.json()
            print(u[:40],r.status_code,flush=True)
        except Exception as e:print(str(e)[:80],flush=True)
        time.sleep(8*(k+1))
    return {'results':[]}
LI='cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa'
# sorte : valeur d'annotation, groupes, (France, Europe, monde)
SO={'empreinte':(26,'Aves,Mammalia,Reptilia,Amphibia',(90,90,110)),'crotte':(25,'Aves,Mammalia,Reptilia,Amphibia,Insecta',(80,70,70)),'plume':(23,'Aves',(200,150,60)),'galle':(29,'',(220,120,30)),'mue':(28,'',(110,60,40)),'oeuf':(30,'',(130,80,50)),'construction':(35,'',(260,150,120)),'mine':(32,'',(130,60,0)),'poil':(31,'Mammalia',(25,20,20))}
f='plus/tr-esp.json'
if os.path.exists(f):E=json.load(open(f))
else:
    E={}
    for s,(v,ic,(a,b,c)) in SO.items():
        for lieu,n in((6753,a),(97391,b),(None,c)):
            if not n:continue
            p=dict(term_id=22,term_value_id=v,quality_grade='research',photo_license=LI,per_page=n,locale='fr')
            if ic:p['iconic_taxa']=ic
            if lieu:p['place_id']=lieu
            for x in g('observations/species_counts',**p)['results']:
                t=x['taxon'];
                if t['rank']=='species' and 'Equus' not in t['name']:E.setdefault(s+':'+str(t['id']),[s,t['id'],t['name'],t.get('preferred_common_name') or 0,t.get('iconic_taxon_name'),x['count'],t['ancestor_ids']])
    json.dump(E,open(f,'w'),ensure_ascii=False)
print(len(E),flush=True);o='plus/tr.jsonl';fait={json.loads(l)['k'] for l in open(o)} if os.path.exists(o) else set();out=open(o,'a')
def un(k):
    s,i,la,fr,ic,n,an=E[k];d=g('observations',taxon_id=i,term_id=22,term_value_id=SO[s][0],quality_grade='research',photo_license=LI,order_by='votes',per_page=14);P=[];q={}
    for x in d['results']:
        A={(a['controlled_attribute_id'],a['controlled_value_id']) for a in x.get('annotations',[])}
        if (17,19) in A or (22,24) in A:continue
        for ph in x['photos'][:1]:
            m=ph['url'].split('?')[0]
            if ph.get('license_code') in LI.split(',') and 'open-data' in m and q.get(x['user']['id'],0)<2:q[x['user']['id']]=q.get(x['user']['id'],0)+1;P.append([ph['id'],m.split('.')[-1],ph.get('attribution',''),ph['license_code'],x['id']])
    return {'k':k,'s':s,'i':i,'l':la,'f':fr,'g':ic,'n':n,'p':P[:5]}
with cf.ThreadPoolExecutor(3) as e:
    for j,r in enumerate(e.map(un,[k for k in E if k not in fait])):
        out.write(json.dumps(r,ensure_ascii=False)+'\n')
        if j%25==0:out.flush();print(j,flush=True)
print('fini')
