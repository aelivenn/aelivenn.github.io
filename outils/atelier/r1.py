"""Récolte : les espèces les plus vues du monde (hors vertébrés terrestres, déjà faits), puis tous les noms français et les photos de référence de chaque espèce."""
import requests,json,time,concurrent.futures as cf,threading,os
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
if not os.path.exists('plus/listes.json'):
    O={}
    def un(a):
        q,p=a;return q,g('observations/species_counts',iconic_taxa=q,quality_grade='research',captive='false',per_page=500,page=p,locale='fr',preferred_place_id=6753)['results']
    J=[(q,p) for q,n in(('Plantae',16),('Fungi',4),('Insecta',12),('Arachnida',2),('Mollusca',3),('Actinopterygii',4),('Animalia',4),('Chromista',1)) for p in range(1,n+1)]
    with cf.ThreadPoolExecutor(4) as e:
        for q,l in e.map(un,J):
            for t in l:
                x=t['taxon'];O[x['id']]=[x['id'],x['name'],x.get('preferred_common_name') or 0,q,x['ancestor_ids'],t['count'],x['rank'],x.get('extinct')]
    json.dump(list(O.values()),open('plus/listes.json','w'),ensure_ascii=False);print(len(O),'listes',flush=True)
L=json.load(open('plus/listes.json'));C=json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'))['e'];M=json.load(open('monde-e.json'))
ids=[r[0] for r in C]+[r[0] for r in M]+[r[0] for r in L if r[6]=='species'];ids=list(dict.fromkeys(ids));f='plus/taxa.jsonl';fait=set()
if os.path.exists(f):fait={json.loads(l)['i'] for l in open(f)}
# d'abord le monde et les plus vus
ids=[i for i in ids if i not in fait];ids=ids[len(C):]+ids[:len(C)] if not fait else ids
P=[ids[k:k+30] for k in range(0,len(ids),30)];print(len(ids),len(P),flush=True);out=open(f,'a')
def tx(l):
    r=g('taxa/'+','.join(map(str,l)),all_names='true',locale='fr',per_page=30)['results'];o=[]
    for t in r:
        ph=[[p['photo']['id'],(p['photo'].get('url') or '').split('?')[0].split('.')[-1],p['photo'].get('attribution_name') or p['photo'].get('attribution') or '',p['photo'].get('license_code'),(p['photo'].get('original_dimensions') or {}).get('width'),(p['photo'].get('original_dimensions') or {}).get('height'),'open-data' in (p['photo'].get('url') or '')] for p in t.get('taxon_photos',[])]
        o.append({'i':t['id'],'l':t['name'],'g':t.get('iconic_taxon_name'),'a':t['ancestor_ids'],'n':t.get('observations_count'),'f':t.get('preferred_common_name'),'x':[n['name'] for n in t.get('names',[]) if n.get('locale')=='fr' and n.get('is_valid')],'s':[n['name'] for n in t.get('names',[]) if n.get('locale')=='sci' and n['name']!=t['name']],'p':ph,'an':[[a['id'],a['rank'],a['name'],a.get('preferred_common_name')] for a in t.get('ancestors') or [] if a['rank'] in('phylum','subphylum','class','order','family')]})
    return o
with cf.ThreadPoolExecutor(5) as e:
    for k,l in enumerate(e.map(tx,P)):
        for o in l:out.write(json.dumps(o,ensure_ascii=False)+'\n')
        if k%20==0:out.flush();print(k,flush=True)
print('fini')
