"""Récolte la liste des espèces observées (iNaturalist, observations confirmées) pour un lieu.
Une requête par seconde au plus. Aucune donnée n'est écrite de mémoire."""
import requests,json,time,sys,os
S=requests.Session(); S.headers['User-Agent']='AelivennApp/0.1 (https://github.com/aelivenn/aelivenn.github.io)'
API='https://api.inaturalist.org/v1/'
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
def g(ch,**p):
    for k in range(6):
        try:
            r=S.get(API+ch,params=p,timeout=60)
            if r.status_code==200: time.sleep(1.05); return r.json()
            print(ch,r.status_code,flush=True)
        except Exception as e: print('err',str(e)[:100],flush=True)
        time.sleep(8*(k+1))
    raise SystemExit('arrêt '+ch)
GROUPES=['Aves','Mammalia','Reptilia','Amphibia','Actinopterygii','Mollusca','Arachnida','Insecta','Plantae','Fungi','Chromista','Protozoa','Animalia']
def lieu(pid,nom):
    f=f'{OUT}/{nom}.json'
    if os.path.exists(f): return
    tout={}
    for gr in GROUPES:
        p=1
        while True:
            d=g('observations/species_counts',place_id=pid,quality_grade='research',per_page=500,page=p,locale='fr',preferred_place_id=6753,iconic_taxa=gr)
            for r in d['results']:
                t=r['taxon']; ph=t.get('default_photo') or {}
                tout[t['id']]=dict(n=r['count'],l=t['name'],f=t.get('preferred_common_name'),g=gr,r=t['rank'],a=t['ancestor_ids'],x=t.get('extinct'),
                    w=t.get('wikipedia_url'),cs=(t.get('conservation_status') or {}).get('status'),
                    p=[ph.get('id'),(ph.get('url') or '').split('?')[0],ph.get('attribution'),ph.get('license_code')])
            print(nom,gr,p,len(d['results']),d['total_results'],flush=True)
            if p*500>=d['total_results'] or p>=20 or not d['results']: break
            p+=1
    json.dump(tout,open(f,'w'),ensure_ascii=False)
for pid,nom in [(30142,'pyrenees-atlantiques'),(6753,'france')]: lieu(pid,nom)
print('FINI')
