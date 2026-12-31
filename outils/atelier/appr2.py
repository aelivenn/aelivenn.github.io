# Apprend à reconnaître le type de cri. Mesure honnête : jamais le même enregistreur dans l'entraînement et l'examen.
import json,sys,numpy as np,collections;sys.path[:0]=['cris','xc','.']
from tri import juge,I;from sklearn.linear_model import LogisticRegression;from sklearn.model_selection import GroupKFold
CL=['chant','appel','vol','alarme','petit','tambour']
L=[json.loads(l) for l in open('xc/ecoute.jsonl')];L=[x for x in L if 'ko' not in x];E=np.fromfile('xc/emp.bin','f4').reshape(-1,1024);n=min(len(E),len(L));L,E=L[:n],E[:n]
A={}
for l in [*open('xc/meta.jsonl'),*open('xc/meta2.jsonl')]:
    for x in json.loads(l)['l']:A[x[0]]=x[2]
B=json.load(open('/home/claude/aelivenn.github.io/donnees/banque.json'))
m=np.array([x['c'] in CL and (x['esp'] or 0)>.4 for x in L]);L=[x for x,k in zip(L,m) if k];E=E[m];E/=np.linalg.norm(E,axis=1,keepdims=True)
y=np.array([CL.index(x['c']) for x in L]);sp=np.array([x['t'] for x in L]);g=np.array([A.get(x['i']) or '?' for x in L]);g=np.unique(g,return_inverse=True)[1]
print(len(L),collections.Counter(x['c'] for x in L),len(set(sp)),'espèces')
MA=np.array([[B.get(str(t),[0,{}])[1].get(c,0) for c in CL] for t in sp],'f4');MA=(MA/np.maximum(MA.sum(1,keepdims=True),1))
def essai(C,al,k=0):
    P=np.zeros((len(y),len(CL)))
    for a,b in GroupKFold(6).split(E,y,g):
        P[b]=LogisticRegression(C=C,max_iter=500,class_weight='balanced').fit(E[a],y[a]).predict_proba(E[b])
        if k: # voisins de la même espèce
            for j in b:
                z=a[sp[a]==sp[j]]
                if len(z)>4:
                    s=E[z]@E[j];w=np.exp(12*(s-s.max()));q=np.bincount(y[z],w,len(CL));cn=np.bincount(y[z],minlength=len(CL));q=q/np.maximum(cn,1)**.5;P[j]*=(q/q.sum()+.08)**k
    P=P*(MA+1e-3)**al*(MA>0);return P/np.maximum(P.sum(1,keepdims=True),1e-9)
if __name__=='__main__':
    for C in(30,100):
        for al in(0,.3):
            for k in(0,1):
                P=essai(C,al,k);q=P.argmax(1);c=P.max(1);print(C,al,k,'juste %.3f'%(q==y).mean(),[(t,'%.2f'%((c>=t).mean()),'%.3f'%((q==y)[c>=t].mean() if (c>=t).any() else 0)) for t in(.6,.8,.9)])
    M=np.zeros((len(CL),)*2,int);np.add.at(M,(y,q),1);print(CL);print(M)
