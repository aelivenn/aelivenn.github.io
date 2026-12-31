# Cherche des sons en plus pour les espèces qui en ont peu de bons
import json,time,requests,collections,sys;sys.path.insert(0,'cris')
from tri import juge
C=json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'));LIB='cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa'
X=[json.loads(l) for l in open('cris/audit.jsonl')];vu={x['i'] for x in X};n=collections.Counter(x['t'] for x in X if juge(x) is None);S=requests.Session();E=[r for r in C['e'] if C['g'][r[3]] in('Aves','Mammalia','Amphibia','Insecta')];t={x['t'] for x in X}
A=[r for r in E if (r[0] in t or C['g'][r[3]] in('Aves','Amphibia') and (r[6] or r[5]>2000)) and n[r[0]]<6];print(len(A),flush=True);O=[];M={}
for q,r in enumerate(A):
    try:time.sleep(1);R=S.get('https://api.inaturalist.org/v1/observations',params=dict(taxon_id=r[0],sounds='true',quality_grade='research',sound_license=LIB,order_by='votes',per_page=60),timeout=60).json()['results']
    except Exception:continue
    k=0
    for o in R:
        if len(o['sounds'])!=1:continue
        s=o['sounds'][0]
        if str(s['id']) in vu or s.get('license_code') not in LIB.split(',') or not s.get('file_url') or s.get('flags'):continue
        O.append([s['id'],r[0],s['file_url']]);M[s['id']]=dict(i=s['id'],f=s['file_url'],t=s.get('file_content_type'),q=(s.get('attribution') or '').replace('(c) ','').split(', some')[0][:60] or o['user']['login'],k=s['license_code'],o=o['id'],d=o.get('observed_on'),n=((o.get('description') or '')+' '+' '.join(o.get('tags') or [])).strip()[:200] or None);k+=1
        if k>=14:break
    if q%50==0:print(q,len(O),flush=True)
mo=json.load(open('cris/modeles.json'))
for t_,l in mo.items():
    for s in l:
        if str(s['i']) not in vu and s['i'] not in M:O.append([s['i'],int(t_),s['f']]);M[s['i']]={**{k:v for k,v in s.items() if k!='t'},'t':None}
json.dump(O,open('cris/plus.json','w'));json.dump(M,open('cris/plus_m.json','w'),ensure_ascii=False);print('fini',len(O))
