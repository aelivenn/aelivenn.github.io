import sys,json,numpy as np;sys.path.insert(0,'/home/claude/travail/beau')
from sklearn.linear_model import LogisticRegression
def charge():
    K=[];E=[]
    for p in(0,1):
        k=json.load(open(f'/home/claude/travail/beau/e{p}.json'));e=np.load(f'/home/claude/travail/beau/e{p}.npy').astype('f4');n=min(len(k),len(e));K+=k[:n];E.append(e[:n])
    return K,np.concatenate(E)
def etiq():
    # planches regardées à l'œil : bons = numéros à garder, le reste est laid (ou l'inverse)
    Y={}
    B=json.load(open('/home/claude/travail/beau/yeux.json'))
    for nom,(sens,l) in B.items():
        P=json.load(open(f'/home/claude/travail/beau/{nom}.json'));l=set(l)
        for n,x in enumerate(P):Y[x[0]]=(0 if n+1 in l else 1) if sens=='bons' else (1 if n+1 in l else 0)
    return Y
def modele(K,E,C=6):
    Y=etiq();ix=[i for i,k in enumerate(K) if k[0] in Y];y=np.array([Y[K[i][0]] for i in ix]);m=E.mean(0);r=np.random.RandomState(0);re=[i for i in r.permutation(len(K))[:900] if K[i][0] not in Y] if sum(y==0)<700 else []
    X=np.concatenate([E[ix],E[re]])-m;yy=np.concatenate([y,np.zeros(len(re))]);w=np.concatenate([np.ones(len(ix)),np.full(len(re),.35)])
    return m,LogisticRegression(C=C*10,max_iter=2000,class_weight='balanced').fit(X,yy,sample_weight=w)
