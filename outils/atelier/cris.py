# Rassemble des sons dont l'auteur a écrit le type (chant, appel, alarme, petit qui réclame, tambourinage), et en tire l'empreinte BirdNET.
import json,re,subprocess,sys,time,urllib.request,urllib.parse,os,numpy as np
import emb
S=emb.session();inp=S.get_inputs()[0].name;NOM={t:i for i,t in json.load(open('/home/claude/aelivenn.github.io/donnees/oiseaux-ia.json'))}
def api(q):
    for k in range(5):
        try:
            time.sleep(1);return json.load(urllib.request.urlopen(urllib.request.Request('https://api.inaturalist.org/v1/observations?'+urllib.parse.urlencode(q),headers={'User-Agent':'Aelivenn/1.0'}),timeout=60))['results']
        except Exception:time.sleep(5*(k+1))
    return []
RE={'alarme':r"\b(alarm\w*|alarme|scold\w*|mobbing)\b",'petit':r"\b(begging|beg|fledglings?|nestlings?|chicks? calling|juv\w* (?:begging|calling)|quémand\w*)\b",'tambour':r"\b(drumming|drums?|tambour\w*)\b",'chant':r"\b(songs?|singing|sang|sings|chant\w*|gesang|singend|canto|cantando|subsong)\b",'appel':r"\b(calls?|calling|flight calls?|contact calls?|cris?|appels?|ruft?|reclamo|llamad\w+)\b"}
RE={k:re.compile(v,re.I) for k,v in RE.items()};NEG=re.compile(r"\b(not|no|or|and|then|followed|also|plus|\?|unsure|maybe|possibly|other|background)\b|\?",re.I)
def etiq(d):
    d=re.sub(r'https?://\S+','',d);h=[k for k in RE if RE[k].search(d)]
    if 'alarme' in h and 'chant' not in h and 'petit' not in h:return 'alarme'
    if 'petit' in h and 'chant' not in h and 'alarme' not in h:return 'petit'
    if 'tambour' in h and 'chant' not in h and not RE['appel'].search(d):return 'tambour'
    if h==['chant']:return 'chant'
    if h==['appel']:return 'appel'
VEUT={'alarme':(['alarm call','alarm','alarme','scolding'],700),'petit':(['begging','juvenile calling','fledgling'],700),'tambour':(['drumming'],250),'chant':(['song','singing','chant','Gesang'],900),'appel':(['call','flight call','contact call','Ruf'],900)}
O=[];vu=set()
for k,(Q,n) in VEUT.items():
    c=0
    for q in Q:
        for lieu in ({'place_id':97391},{}):
            for pg in range(1,8):
                if c>=n:break
                R=api(dict(taxon_id=3,sounds='true',quality_grade='research',q=q,search_on='description',per_page=200,page=pg,order_by='votes',**lieu))
                for o in R:
                    d=o.get('description') or ''
                    if o['id'] in vu or len(o['sounds'])!=1 or len(d)>400 or etiq(d)!=k:continue
                    s=o['sounds'][0]
                    if not s.get('file_url'):continue
                    vu.add(o['id']);O.append([k,o['taxon']['id'],o['taxon'].get('ancestor_ids',[])[-3:],o['user']['id'],s['file_url'],o['id'],d[:120],bool(lieu)]);c+=1
                if len(R)<200:break
    print(k,c,flush=True)
json.dump(O,open('cris/liste.json','w'),ensure_ascii=False)
E=[];K=[]
import random;random.seed(1);random.shuffle(O)
for n,o in enumerate(O):
    try:
        b=urllib.request.urlopen(urllib.request.Request(o[4],headers={'User-Agent':'Aelivenn/1.0'}),timeout=60).read();time.sleep(.35);open('/tmp/c.bin','wb').write(b)
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/c.bin','-t','45','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,timeout=90).stdout,'f4')
        if len(a)<36000:continue
        a=np.pad(a,(0,max(0,144000-len(a))));m=[]
        for d in range(0,max(1,len(a)-143999),72000):
            r=S.run(None,{inp:a[None,d:d+144000]});p=r[0][0];i=NOM.get(o[1]);m.append((float(p[i]) if i is not None else float(p.max()),r[1].reshape(-1)))
        m.sort(key=lambda x:-x[0]);E.append(np.mean([x[1] for x in m[:3]],0));K.append(o)
    except Exception as x:print('ko',repr(x)[:60],flush=True)
    if n%200==199:np.save('cris/e.npy',np.array(E,'f4'));json.dump(K,open('cris/k.json','w'),ensure_ascii=False);print(n+1,len(O),flush=True)
np.save('cris/e.npy',np.array(E,'f4'));json.dump(K,open('cris/k.json','w'),ensure_ascii=False);print('fini',len(K))
