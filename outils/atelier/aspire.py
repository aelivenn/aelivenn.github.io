# Lit les archives publiques BirdSet (Xeno-canto, université de Kassel) à la volée et ne garde que les sons voulus.
import json,subprocess,tarfile,sys,os,collections,re,time,threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'xc');from types_ import cat
os.makedirs('xc/son',exist_ok=True);V={}
for l in [*open('xc/meta.jsonl'),*open('xc/meta2.jsonl')]:
    r=json.loads(l)
    for i,b,q,k,d,sx,ls,cc in r['l']:
        c=cat(b);m=re.match(r'(\d+)',d or '')
        if c and '-nd' not in k and i<900000 and m and 3<=int(m[1])<=240:V[i]=(r['t'],c)
MAX=dict(chant=30,appel=30,vol=25,alarme=60,petit=60,detresse=99,parade=40,tambour=40,bec=40,ailes=30);N=collections.Counter();K=threading.Lock();vu=set()
for f in os.listdir('xc/son'):
    i=int(f[2:].split('.')[0]);vu.add(i);N[V.get(i)]+=1
print('voulus',len(V),'déjà',len(vu),flush=True);B='https://huggingface.co/datasets/DBD-research-group/BirdSet/resolve/data/XCL/XCL_shard_%04d.tar.gz'
def un(s):
    if os.path.exists(f'xc/ok{s}'):return
    t0=time.time();p=subprocess.Popen(f"curl -sL --retry 3 {B%s} | gzip -dc",shell=True,stdout=subprocess.PIPE,bufsize=1<<20);n=v=0
    try:
        T=tarfile.open(fileobj=p.stdout,mode='r|')
        for m in T:
            T.members=[];v+=1;i=re.search(r'XC(\d+)\.ogg',m.name)
            if not i or int(i[1]) not in V or m.size>9e6:continue
            i=int(i[1]);c=V[i]
            with K:
                if i in vu or N[c]>=MAX[c[1]]:continue
                N[c]+=1;vu.add(i)
            open(f'xc/son/XC{i}.ogg','wb').write(T.extractfile(m).read());n+=1
        open(f'xc/ok{s}','w').write(f'{v} {n}')
    except Exception as x:print(s,repr(x)[:200],flush=True)
    p.kill();print('archive',s,'lus',v,'gardés',n,'total',len(vu),round(time.time()-t0),'s',time.strftime('%T'),flush=True)
a,b=map(int,sys.argv[1:3])
with ThreadPoolExecutor(3) as X:list(X.map(un,range(a,b)))
print('fini')
