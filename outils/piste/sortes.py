import numpy as np,json,time
from sonde import Sonde
from appr3 import Pile,Vue
import appr3
G={x['i']:x for x in json.load(open('genre.json'))};J=appr3.J
P=Pile(['g0','v0']);r=np.random.default_rng(1);u=[];c=[]
for i,v in zip(P.I,P.v):
    if v=='g0':c.append(G[i]['c']);u.append('e%d'%G[i]['e'])
    else:c.append('empreinte');u.append('u%d'%J[i]['u'])
c=np.array(c);u=np.array(u);keep=np.ones(len(c),bool);e=np.where((c=='empreinte'))[0];keep[r.permutation(e)[2200:]]=0
K=sorted(set(c));y=np.array([K.index(x) for x in c]);U=sorted(set(u));r.shuffle(U);te=np.isin(u,U[:len(U)//6]);n=np.bincount(y[keep],minlength=len(K));cw=np.clip((n.mean()/n)**.5,.5,3).astype('f4')
tr=np.where(keep&~te)[0];a=np.where(keep&te)[0];m=Sonde(H=6,ep=18,drop=.4,wd=.05).fit(Vue(P,tr),y[tr],len(K),cw=cw);p=m.proba(Vue(P,a));o=p.argsort(1)[:,::-1];yt=y[a];print('top1 %.3f top2 %.3f'%((o[:,0]==yt).mean(),(o[:,:2]==yt[:,None]).any(1).mean()))
for k,x in enumerate(K):
    q=yt==k;print(x,q.sum(),'%.2f'%(o[q,0]==k).mean(),[K[j] for j in np.bincount(o[q,0],minlength=len(K)).argsort()[::-1][:3]])
al=np.where(keep)[0];m=Sonde(H=6,ep=18,drop=.4,wd=.05).fit(Vue(P,al),y[al],len(K),cw=cw);np.savez('mod-sortes.npz',m=m.m,e=m.e,Q=m.Q,W=m.W,b=m.b);json.dump(K,open('K-sortes.json','w'))
