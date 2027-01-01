import numpy as np,json,time
from sonde import Sonde
from appr3 import Pile,Vue,J,fus
import loc
P=Pile(['v0','v1','w0','v2']);y0=np.array([fus.get(J[i]['c'],J[i]['c']) for i in P.I]);u=np.array([J[i]['u'] for i in P.I]);v=np.array(P.v);K=json.load(open('K.json'));y=np.array([K.index(c) for c in y0]);r=np.random.default_rng(0);U=sorted({J[i]['u'] for i in json.load(open('jeu-i.json'))});r.shuffle(U);te=np.isin(u,U[:len(U)//5]);tr=np.where(~te)[0];n=np.bincount(y[tr],minlength=len(K));cw=np.clip((n.mean()/n)**.5,.5,3).astype('f4');t=time.time()
m=Sonde(H=12,ep=14,drop=.5,wd=.05).fit(Vue(P,tr),y[tr],len(K),cw=cw);print(round(time.time()-t),flush=True);R={}
a=np.where(te&(v=='v0'))[0];I=[P.I[j] for j in a]
for n in('v0','v1','v2'):
    b=np.where(te&(v==n))[0];d=dict(zip([P.I[j] for j in b],np.log(m.proba(Vue(P,b))+1e-7)));R[n]=np.array([d.get(i,np.zeros(len(K))) for i in I])
for nom,S in(('v0',R['v0']),('v2',R['v2']),('v0v2',R['v0']+R['v2']),('tout',R['v0']+R['v1']+R['v2'])):
    k=nom.count('v') if nom!='tout' else 3;np.savez('ev-'+nom+'.npz',S=S/k,y=y[a],i=np.array(I));
    d=S/k;p=np.exp(d-d.max(1,keepdims=True))*loc.P;p/=p.sum(1,keepdims=True);o=p.argsort(1)[:,::-1];ok=loc.P[y[a]]>=.45;yt=y[a];t1=(o[:,0]==yt)[ok];t3=(o[:,:3]==yt[:,None]).any(1)[ok];c=p.max(1)[ok];g=np.array([loc.G[K[q]]==loc.G[K[w]] for q,w in zip(o[ok,0],yt[ok])])
    print(nom,ok.sum(),'top1 %.3f top3 %.3f forme %.3f'%(t1.mean(),t3.mean(),g.mean()),[(s,round(float((c>=s).mean()),2),round(float(t1[c>=s].mean()),2)) for s in(.3,.5,.7)],'sanglier %.2f %.2f'%((o[yt==K.index('sanglier'),0]==K.index('sanglier')).mean(),(o[yt==K.index('sanglier'),:3]==K.index('sanglier')).any(1).mean()),flush=True)
np.savez('mod-ap4.npz',m=m.m,e=m.e,Q=m.Q,W=m.W,b=m.b)
