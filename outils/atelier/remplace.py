# Cherche une photo sûre pour chaque portrait à changer : observation confirmée, libre, animal vivant, et reconnue par l'image.
import json,sys,os,re,time,urllib.request,urllib.parse,concurrent.futures as cf;sys.path.insert(0,'/home/claude/travail/verif')
from oeil import *
C=json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'));N={r[0]:r[3] for r in C['e']}
LIB='cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa';KO=re.compile(r'\b(dead|mort[es]?|muert[oa]s?|roadkill|road kill|carcass|cadavre|cadaver|hunt\w*|chass\w*|shot|skull|crâne|skelet\w*|squelette|specimen|museum|morto|tot|totfund|atropell\w*|necrop\w*|killed|trapped|captive)\b',re.I)
import collections
def api(q):
    for k in range(5):
        try:return json.load(urllib.request.urlopen(urllib.request.Request('https://api.inaturalist.org/v1/observations?'+urllib.parse.urlencode(q),headers={'User-Agent':'Aelivenn/1.0 (verification des photos)'}),timeout=40))
        except Exception as e:time.sleep(4*(k+1))
    return {'results':[]}
def cherche(t,sauf):
    L=[];vu=set()
    for ord in ('votes','created_at'):
        for o in api(dict(taxon_id=t,quality_grade='research',photo_license=LIB,order_by=ord,per_page=30))['results']:
            if o['id'] in vu:continue
            vu.add(o['id']);a={(x['controlled_attribute_id'],x['controlled_value_id']) for x in o.get('annotations',[])}
            if (17,19) in a or any(x==22 and v!=24 for x,v in a) or KO.search((o.get('description') or '')+' '+' '.join(o.get('tags') or [])) or o.get('captive'):continue
            p=(o.get('photos') or [None])[0]
            if not p or p.get('license_code') not in LIB.split(',') or p['id'] in sauf:continue
            u=p['url']
            if 'inaturalist-open-data' not in u:continue
            q=re.match(r'\(c\)\s*(.+?),\s',p.get('attribution') or '');L.append([p['id'],t,'r',u.split('.')[-1].split('?')[0],(q[1] if q else None) or o['user'].get('name') or o['user']['login'],LIB.split(',').index(p['license_code']),o['id'],(p.get('original_dimensions') or {}).get('width',0)])
        time.sleep(.9)
        if len(L)>=5:break
    return L[:7]
if __name__=='__main__':
    F='/home/claude/travail/verif/neufs.jsonl';fait={json.loads(l)['t'] for l in open(F)} if os.path.exists(F) else set();A=json.load(open(sys.argv[1]));print(len(A),flush=True)
    with open(F,'a') as f,cf.ThreadPoolExecutor(8) as ex:
        for n,(t,sauf) in enumerate(A):
            if t in fait:continue
            L=cherche(t,set(sauf));R=[]
            for p,i in zip(L,ex.map(im,L)):
                if isinstance(i,str):continue
                e=S.run(None,{nom:i[None].astype('f4')})[0].reshape(-1);e/=np.linalg.norm(e);s=100*(M@e);q=pos.get(t);r=int((s>s[q]).sum())+1 if q is not None else 0;z=np.exp(s-s.max());z/=z.sum();R.append([p[0],p[3],p[4],p[5],p[6],r,round(float(z[q]),3) if q is not None else None,p[7]])
            R.sort(key=lambda x:(x[5],-(x[6] or 0)));f.write(json.dumps({'t':t,'c':R[:6]},ensure_ascii=False)+'\n');f.flush()
            if n%50==0:print(n,flush=True)
    print('fini')
