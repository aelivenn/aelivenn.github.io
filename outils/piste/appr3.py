import numpy as np,json,sys,time,os
from sonde import Sonde
J={x['i']:x for x in json.load(open('jeu.json'))+json.load(open('jeu2.json'))}
class Pile:
    def __init__(s,noms):
        s.V=[];s.ix=[];s.I=[];s.v=[]
        for n in noms:
            for k in (0,1):
                v=np.load(f'{n}-{k}.npy',mmap_mode='r');ok=np.load(f'{n}-{k}-ok.npy');i=json.load(open(f'{n}-{k}.json'))
                for a,(b,o) in enumerate(zip(i,ok)):
                    if o:s.ix.append((len(s.V),a));s.I.append(b);s.v.append(n)
                s.V.append(v)
        s.ix=np.array(s.ix);s.shape=(len(s.ix),145,384)
    def __len__(s):return len(s.ix)
    def __getitem__(s,j):
        q=s.ix[j];r=np.empty((len(q),145,384),'f2')
        for a in set(q[:,0]):m=q[:,0]==a;r[m]=s.V[a][q[m,1]]
        return r
class Vue:
    def __init__(s,P,j):s.P=P;s.j=j;s.shape=(len(j),145,384)
    def __len__(s):return len(s.j)
    def __getitem__(s,i):return s.P[s.j[i]]
fus={'loup':'chien'}
if __name__=='__main__':
    noms=sys.argv[1].split(',');P=Pile(noms);y0=np.array([fus.get(J[i]['c'],J[i]['c']) for i in P.I]);u=np.array([J[i]['u'] for i in P.I]);s=np.array([J[i]['s'] for i in P.I]);v=np.array(P.v)
    K=sorted(set(y0));y=np.array([K.index(c) for c in y0]);r=np.random.default_rng(0);U=sorted({J[i]['u'] for i in json.load(open('jeu-i.json'))});r.shuffle(U);te=np.isin(u,U[:len(U)//5]);print(len(y),len(K),te.sum(),flush=True)
    n=np.bincount(y[~te],minlength=len(K));cw=np.clip((n.mean()/n)**.5,.5,3).astype('f4');tr=np.where(~te)[0]
    for nom,cfg in (('a',dict(H=12,ep=16,drop=.5,wd=.05)),('b',dict(H=16,ep=16,drop=.5,wd=.1,ls=.15))):
        t=time.time();m=Sonde(**cfg).fit(Vue(P,tr),y[tr],len(K),cw=cw);a=np.where(te&(v=='v0'))[0];b=np.where(te&(v=='v1'))[0];pa=np.log(m.proba(Vue(P,a))+1e-7);pb=np.log(m.proba(Vue(P,b))+1e-7);d={P.I[j]:q for j,q in zip(b,pb)};S=pa+np.array([d.get(P.I[j],0*pa[0]) for j in a])
        for l,R in (('1 vue',pa),('2 vues',S)):
            o=R.argsort(1)[:,::-1];yt=y[a];k1=o[:,0]==yt;k3=(o[:,:3]==yt[:,None]).any(1);bo=s[a]=='boue';print(nom,l,round(time.time()-t),'top1 %.3f top3 %.3f | boue %.3f %.3f'%(k1.mean(),k3.mean(),k1[bo].mean(),k3[bo].mean()),flush=True)
        np.savez(f'mod-{nom}.npz',m=m.m,e=m.e,Q=m.Q,W=m.W,b=m.b);np.savez(f'ev-{nom}.npz',S=S,y=yt,i=np.array([P.I[j] for j in a]));json.dump(K,open(f'K.json','w'))
    for k,c in enumerate(K):
        q=(yt==k)&bo
        if q.sum():print(c,q.sum(),'%.2f %.2f'%(k1[q].mean(),k3[q].mean()),[K[j] for j in np.bincount(o[q,0],minlength=len(K)).argsort()[::-1][:3]])
