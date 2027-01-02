import json,numpy as np,sys,subprocess,re,struct
R='/home/claude/aelivenn.github.io/';C=json.load(open(R+'donnees/catalogue.json'))['e'];N=json.load(open(R+'donnees/noms.json'));K=json.load(open('../compte/cles.json'))
J=json.load(open('tol2.json'));P={}
for n,(t,_) in enumerate(J):
    if t[5] and t[6]:P.setdefault((t[5]+' '+t[6]).lower(),[]).append(n)
def col(r):
    for o in [r[1]]+[x for x in N.get(str(r[0]),'').split('|') if len(x.split())==2 and x.split()[1].islower()]+[(K.get(str(r[0])) or [0,0,''])[2] or '']:
        if o.lower() in P:return P[o.lower()],o
    return None,None
W={};anc=0;non=[]
for r in C:
    p,o=col(r)
    if p:W[r[0]]=p;anc+=o!=r[1]
    else:non.append((r[6],r[2] or r[1]))
print(len(W),'sur',len(C),'par ancien nom',anc,'sans',len(non),sorted(non,reverse=True,key=lambda x:x[0])[:20],flush=True)
cols=sorted({c for p in W.values() for c in p});ix=np.array(cols);D=867455
U='https://huggingface.co/datasets/imageomics/TreeOfLife-200M/resolve/main/embeddings/txt_emb_bioclip-2.npy'
p=subprocess.Popen(['curl','-sL','--retry','5',U],stdout=subprocess.PIPE);h=p.stdout.read(10);p.stdout.read(struct.unpack('<H',h[8:10])[0]);X=np.empty((768,len(ix)),'f4')
for i in range(768):
    b=p.stdout.read(D*4)
    if len(b)<D*4:raise SystemExit(f'coupé {i}')
    X[i]=np.frombuffer(b,'<f4')[ix]
    if i%100==0:print(i,flush=True)
X=X.T;X/=np.linalg.norm(X,axis=1,keepdims=True);pos={c:k for k,c in enumerate(cols)};I=sorted(W);M=np.stack([X[[pos[c] for c in W[i]]].mean(0) for i in I]);M/=np.linalg.norm(M,axis=1,keepdims=True);np.save('txt-M.npy',M);np.save('txt-ids.npy',np.array(I,'u4'));print('FINI',M.shape)
a=np.load('ids.npy');m=np.load('M.npy');q={int(i):k for k,i in enumerate(a)};s=[float(M[k]@m[q[i]]) for k,i in enumerate(I) if i in q];print('ressemblance avec l’ancienne table',np.percentile(s,[1,10,50,90]))
