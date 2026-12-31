# Écoute chaque son récolté : garde le meilleur passage, contrôle voix/moteur/étouffé (mêmes règles que les autres), et prend l'empreinte du cri.
import json,os,sys,re,time,subprocess,numpy as np
sys.path[:0]=['.','xc','cris'];from types_ import cat;sys.argv=['x','/dev/null.json','/tmp/rien.jsonl']
src=open('cris/../audit2.py').read() if os.path.exists('audit2.py') else ''
i=src.index('C=json.load(open(A');j=src.index('def juge(a,t):');k=src.index('with ThreadPoolExecutor(4)')
src=src.replace('intra_op_num_threads=2','intra_op_num_threads=1');exec(src[:i]);exec(src[j:k])

MET={}
for l in [*open('xc/meta.jsonl'),*open('xc/meta2.jsonl')]:
    r=json.loads(l)
    for x in r['l']:MET[x[0]]=(r['t'],cat(x[1]),x)
OUT='xc/ecoute.jsonl';vu={json.loads(l)['i'] for l in open(OUT)} if os.path.exists(OUT) else set();EF=open('xc/emp.bin','ab');n=0;import collections;NB=collections.Counter();CAP=dict(detresse=99,parade=20,bec=20,alarme=24,petit=24,tambour=16,ailes=10,vol=12,chant=12,appel=14);from tri import juge as OKI;[NB.update([(x['t'],x['c'])]) for x in map(json.loads,open(OUT)) if 'c' in x and not OKI(x)] if os.path.exists(OUT) else 0;os.makedirs('xc/ex',exist_ok=True)
GP=json.load(open(A+'donnees/groupes.json'))['e'];CC=json.load(open(A+'donnees/catalogue.json'));LOC={r[0]:(0 if str(r[0]) in GP and r[5]>3000 else 1 if str(r[0]) in GP else 2 if r[5]>3000 else 3) for r in CC['e']};import collections as cc;print(cc.Counter(LOC[r[0]] for r in CC['e'] if CC['g'][r[3]]=='Aves'))
print('prêt',len(NOM),flush=True)
def lis(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-t','60','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,timeout=90).stdout,'f4')
HOP=lambda n:72000 if n<48000*15 else 144000
def passage(a,k):
    a=np.pad(a,(0,max(0,144000-len(a))));P=[];X=[]
    for q in range(0,len(a)-143999,HOP(len(a))):
        z,e=S.run(None,{inp:a[None,q:q+144000]})[:2];z=z[0];P.append(float(1/(1+np.exp(-z[k])) if k is not None else 0));X.append(e.reshape(-1))
    P=np.array(P);b=int(P.argmax());w=min(7 if HOP(len(a))>72000 else 12,len(P));o=[P[s:s+w-1].mean() if w>1 else P[s] for s in range(max(1,len(P)-w+1))];s=int(np.argmax(o))
    return P,X[b],b*HOP(len(a)),s*HOP(len(a))
while 1:
    T=[f for f in os.listdir('xc/son') if int(f[2:-4]) not in vu and time.time()-os.path.getmtime('xc/son/'+f)>3]
    if not T:
        if os.path.exists('xc/fini'):break
        time.sleep(10);continue
    RANG=dict(detresse=0,parade=1,bec=1,alarme=2,petit=2,tambour=3,ailes=4,vol=5,chant=-2,appel=-1)
    T.sort(key=lambda f:(LOC.get(MET.get(int(f[2:-4]),(0,None))[0],3) if NB[MET.get(int(f[2:-4]),(0,None))[:2]]<4 else 4,NB[MET.get(int(f[2:-4]),(0,None))[:2]]//2,RANG.get(MET.get(int(f[2:-4]),(0,None))[1],9)))
    for f in T[:400]:
        i=int(f[2:-4]);vu.add(i);v=MET.get(i)
        if not v or NB[v[:2]]>=CAP[v[1]]:continue
        try:
            a=lis('xc/son/'+f)
            if len(a)<24000:raise ValueError('court')
            k=NOM.get(v[0]);P,e,b,s=passage(a,k);x=a[s:s+int(48000*14)];r=juge(x,(i,v[0]));r['c']=v[1];r['s']=round(s/48000,1);r['p']=round(float(P.max()),2);r['b']=round(b/48000,1);r['e']=1;NB[v[:2]]+=OKI(r) is None
            EF.write(np.float32(e).tobytes());EF.flush()
        except Exception as z:r={'i':i,'t':v[0],'ko':str(z)[:60]}
        open(OUT,'a').write(json.dumps(r,ensure_ascii=False)+'\n');n+=1
        if n%100==0:print(n,len(T),time.strftime('%T'),flush=True)
print('fini')
