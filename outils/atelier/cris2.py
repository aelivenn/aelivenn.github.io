# Suite de cris.py : quatre téléchargements à la fois, reprise possible.
import json,glob,subprocess,random,urllib.request,time,numpy as np,emb
from concurrent.futures import ThreadPoolExecutor
A='/home/claude/aelivenn.github.io/';S=emb.session();inp=S.get_inputs()[0].name;NOM={t:i for i,t in json.load(open(A+'donnees/oiseaux-ia.json'))};O=json.load(open('cris/liste.json'));random.seed(1);random.shuffle(O)
C=json.load(open(A+'donnees/catalogue.json'));B={r[0] for r in C['e'] if C['g'][r[3]]=='Aves'};L=[]
for p in glob.glob(A+'donnees/fiches/[0-9]*.json'):
    d=json.load(open(p))
    if d['i'] in B:L+=[('f',s['i'],d['i'],s['f'],s.get('n')) for s in (d.get('sons') or {}).get('liste',[]) if not s.get('loc')]
T=[]
for i in range(max(len(O),len(L))):
    if i<len(O):T.append(('a',O[i][5],O[i][1],O[i][4],O[i]))
    if i<len(L):T.append(L[i])
def prend(t):
    try:
        b=urllib.request.urlopen(urllib.request.Request(t[3],headers={'User-Agent':'Aelivenn/1.0','Range':'bytes=0-5000000'}),timeout=40).read();return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-t','30','-ac','1','-ar','48000','-f','f32le','-'],input=b,capture_output=True,timeout=60).stdout,'f4')
    except Exception as x:return None
E=[];K=[];FE=[];FK=[]
def garde():
    np.save('cris/e.npy',np.array(E,'f4'));json.dump(K,open('cris/k.json','w'),ensure_ascii=False);np.save('cris/fe.npy',np.array(FE,'f4'));json.dump(FK,open('cris/fk.json','w'),ensure_ascii=False)
with ThreadPoolExecutor(4) as X:
    for d in range(0,len(T),40):
        for t,a in zip(T[d:d+40],X.map(prend,T[d:d+40])):
            if a is None or len(a)<36000:continue
            a=np.pad(a,(0,max(0,144000-len(a))));m=[]
            for q in range(0,max(1,len(a)-143999),72000):
                r=S.run(None,{inp:a[None,q:q+144000]});p=r[0][0];i=NOM.get(t[2]);m.append((float(p[i]) if i is not None else float(p.max()),r[1].reshape(-1)))
            m.sort(key=lambda x:-x[0]);e=np.mean([x[1] for x in m[:3]],0)
            if t[0]=='a':E.append(e);K.append(t[4])
            else:FE.append(e);FK.append([t[1],t[2],t[4]])
        if d%200==0:garde();print(d+40,len(T),time.strftime('%H:%M:%S'),flush=True)
garde();print('fini',len(K),len(FK))
