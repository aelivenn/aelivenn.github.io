# Empreinte CLIP de toutes les photos montrées par l'appli : celles des fiches, puis les portraits d'ici, puis le reste du monde.
import json,sys,os,time,glob,numpy as np
os.chdir('/home/claude/travail/clip');P=int(sys.argv[1]);sys.argv=['x'];sys.path.insert(0,'.')
import c
from concurrent.futures import ThreadPoolExecutor as T
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));W=json.load(open(A+'monde.json'));L=[];vu=set()
def m(i,e,t,k):
    if i not in vu:vu.add(i);L.append((i,e,t,k))
for p in sorted(glob.glob(A+'fiches/[0-9]*.json')):
    d=json.load(open(p))
    for x in d['photos']:m(x['i'],x['e'],d['i'],'f')
for r in sorted(C['e'],key=lambda r:-(r[6] or 0)):
    if r[9]:m(r[9][0],r[9][1],r[0],'c')
for r in W['e']:
    if r[7]:m(r[7][0],r[7][1],r[0],'m')
L=L[P::2];O=f'/home/claude/travail/beau/e{P}';K=json.load(open(O+'.json')) if os.path.exists(O+'.json') else [];E=list(np.load(O+'.npy')) if K else [];fa={k[0] for k in K};L=[x for x in L if x[0] not in fa];print(len(L),flush=True)
def emb(a):
    # tout le cadre, pas seulement le milieu : on veut voir ce qui traîne sur les bords
    a=a.resize((224,224),c.Image.BICUBIC);v=c.ses.run(['image_embeds'],{'pixel_values':((np.asarray(a,'f4')/255-c.mu)/c.sd).transpose(2,0,1)[None]})[0][0];return v/np.linalg.norm(v)
def garde():np.save(O+'.npy',np.array(E,'f2'));json.dump(K,open(O+'.json','w'))
with T(6) as X:
    for d in range(0,len(L),200):
        for x,a in X.map(c.g,L[d:d+200]):
            if a is None:continue
            E.append(emb(a));K.append(list(x)+[a.size[0],a.size[1]])
        garde()
        if d%1000==0:print(d+200,len(L),time.strftime('%T'),flush=True)
print('fini')
