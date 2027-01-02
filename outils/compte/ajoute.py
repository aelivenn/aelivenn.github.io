# Espèces notées ici (au moins 3 fois) et absentes de l'appli : on retrouve leur numéro iNaturalist
import json,subprocess,time,os,urllib.parse as q
R=json.load(open('manque.json'));AU={str(k) for l in json.load(open('autres.json')).values() for k in l};S={str(x) for v in json.load(open('sur.json')).values() for x in ([v] if not isinstance(v,list) else v)}
O=json.load(open('ajoute.json')) if os.path.exists('ajoute.json') else {}
L=[r for r in R if r[1] not in AU and r[1] not in S and r[1] not in O and r[3] not in('Bacillariophyceae','Dinophyceae') and r[2]];print(len(L),flush=True)
for n,(c,k,l,*x) in enumerate(L):
    d=None
    for t in range(6):
        r=subprocess.run(['curl','-s','-m','30','https://api.inaturalist.org/v1/taxa?'+q.urlencode(dict(q=l,rank='species',is_active='true',per_page=5,locale='fr',preferred_place_id=6753))],capture_output=True)
        try:d=json.loads(r.stdout)['results'];break
        except Exception:time.sleep(5*(t+1))
    if d is None:continue
    t=next((t for t in d if t['name']==l),None) or next((t for t in d if t.get('matched_term')==l),None)
    p=t and t.get('default_photo') or {}
    O[k]=[c,l,t and t['id'],t and t['name'],t and t.get('preferred_common_name'),t and t.get('iconic_taxon_name'),t and t['ancestor_ids'],t and t.get('observations_count'),[p.get('id'),p.get('url'),p.get('attribution'),p.get('license_code')]]
    if n%25==0:json.dump(O,open('ajoute.json','w'),ensure_ascii=False);print(n,flush=True)
    time.sleep(.6)
json.dump(O,open('ajoute.json','w'),ensure_ascii=False);print('FINI',len(O),flush=True)
