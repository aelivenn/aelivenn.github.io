"""Mois d'observation par espèce (64 et France) et noms des familles, ordres, genres."""
import json,sys,os
sys.argv=['x','/home/claude/travail/cat']
src=open('outils/catalogue.py').read().split("GROUPES=")[0]; exec(src)
def mois(pid,nom):
    f=f'{OUT}/mois-{nom}.json'
    if os.path.exists(f): return
    M={}
    for m in range(1,13):
        p=1
        while True:
            d=g('observations/species_counts',place_id=pid,quality_grade='research',per_page=500,page=p,month=m)
            for r in d['results']: M.setdefault(str(r['taxon']['id']),[0]*12)[m-1]=r['count']
            if p*500>=d['total_results'] or p>=20 or not d['results']: break
            p+=1
        print(nom,m,d['total_results'],len(M),flush=True)
    json.dump(M,open(f,'w'))
def ancetres():
    f=f'{OUT}/ancetres.json'; A=json.load(open(f)) if os.path.exists(f) else {}
    ids=set()
    for n in ['france','pyrenees-atlantiques']:
        for t in json.load(open(f'{OUT}/{n}.json')).values(): ids|={str(i) for i in t['a'][:-1]}
    ids=sorted(i for i in ids if i not in A); print('ancetres',len(ids),flush=True)
    for k in range(0,len(ids),30):
        d=g('taxa',id=','.join(ids[k:k+30]),locale='fr',preferred_place_id=6753,per_page=30)
        for t in d['results']: A[str(t['id'])]=[t['rank'],t['name'],t.get('preferred_common_name')]
        if k%1500==0: print(k,flush=True); json.dump(A,open(f,'w'),ensure_ascii=False)
    json.dump(A,open(f,'w'),ensure_ascii=False)
mois(30142,'64'); ancetres(); mois(6753,'fr'); print('FINI')
