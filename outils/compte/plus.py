# Espèces d'ici qui ont moins de 9 bonnes photos : on en cherche d'autres dans les observations confirmées, sauvages, vivantes, les plus aimées
import json,subprocess,time,urllib.parse as q,os
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));G=json.load(open('gal.json'));K=C['k'];N={}
for l in open('../clip/mort.jsonl'):x=json.loads(l);N[x[0]]=x[1]
P=json.load(open('plus.json')) if os.path.exists('plus.json') else {}
def bonnes(r):
    b=C['g'][r[3]] not in('Plantae','Fungi','Chromista','Protozoa');return len({p[0] for p in G.get(str(r[0]),[]) if min(p[4],p[5])>=500 and (not b or N.get(p[0],1)<=.3)}|({r[9][0]} if r[9] else set()))
L=sorted([(bonnes(r)>=3,-r[6],r[0]) for r in C['e'] if (r[6] or str(r[0]) in G0) and bonnes(r)<7 and str(r[0]) not in P] if (G0:=json.load(open(A+'groupes.json'))['e']) else []);print(len(L),sum(not x[0] for x in L),flush=True)
for n,(_,_,i) in enumerate(L):
    for t in range(6):
        r=subprocess.run(['curl','-s','-m','40','https://api.inaturalist.org/v1/observations?'+q.urlencode(dict(taxon_id=i,quality_grade='research',captive='false',photos='true',photo_license='cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa',without_term_value_id=19,order_by='votes',per_page=20))],capture_output=True)
        try:d=json.loads(r.stdout)['results'];break
        except Exception:time.sleep(5*(t+1));d=None
    if d is None:continue
    o=[];nb={}
    for x in d:
        for p in x['photos'][:2]:
            w=(p.get('original_dimensions') or {});u=p['url'];k=p.get('license_code')
            if k not in K or min(w.get('width') or 0,w.get('height') or 0)<700:continue
            if 'inaturalist-open-data' not in u:continue
            o.append([p['id'],u.split('.')[-1].split('?')[0],(x['user'].get('name') or x['user']['login'])[:60],k,w['width'],w['height']])
    P[str(i)]=o[:14]
    if n%50==0:json.dump(P,open('plus.json','w'),ensure_ascii=False);print(n,flush=True)
    time.sleep(.75)
json.dump(P,open('plus.json','w'),ensure_ascii=False);print('FINI',len(P),flush=True)
