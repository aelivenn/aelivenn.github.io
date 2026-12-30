"""Pour les espèces dont la photo par défaut n'est pas libre : la plus aimée des photos libres, animal vivant confirmé."""
import json,os,sys
sys.argv=['x','/home/claude/travail/cat'];exec(open('outils/catalogue.py').read().split("GROUPES=")[0])
F=OUT+'/photos-libres.json';P=json.load(open(F)) if os.path.exists(F) else {}
C=json.load(open('donnees/catalogue.json'));L=[r for r in C['e'] if not r[9] and str(r[0]) not in P];L.sort(key=lambda r:(-(r[6]>0),-r[6],-r[5]));print(len(L),flush=True)
LIB='cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa'
for k,r in enumerate(L):
    bete=C['g'][r[3]] not in('Plantae','Fungi','Protozoa')
    d=g('observations',taxon_id=r[0],quality_grade='research',photo_license=LIB,order_by='votes',per_page=5,**(dict(term_id=17,term_value_id=18) if bete else {}))
    x=None
    for o in d['results']:
        x=next((p for p in o.get('photos',[]) if p.get('license_code') and 'inaturalist-open-data' in p['url'] and 'nd' not in p['license_code']),None)
        if x: break
    P[str(r[0])]=[x['id'],x['url'].split('?')[0],x['attribution'],x['license_code']] if x else [None,None,None,None]
    if k%50==0: json.dump(P,open(F,'w'),ensure_ascii=False);print(k,sum(1 for v in P.values() if v[0]),flush=True)
json.dump(P,open(F,'w'),ensure_ascii=False);print('FINI')
