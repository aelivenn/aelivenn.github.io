import sys;sys.argv=['x']
import numpy as np,appr5,loc,json;from note5 import ch
I,Y,b3=appr5.examen(ch('b3'));_,_,ap=appr5.examen(ch('ap4'));D=np.load('bag.npz');R={n:D[n] for n in('a5','b1','b2')};R['b3']=b3;R['ap4']=ap;np.savez('bag5.npz',I=I,Y=Y,**R)
P,y,te=appr5.charge(['v0','v1','w0','v2','t3']);n=np.bincount(y[~te&(y>=0)],minlength=appr5.nK);lf=np.log(n/n.mean());np.save('lf.npy',lf);X=np.load('leo.npz')['D'];LE={k:np.log(ch(k).proba(X)+1e-7) for k in R};np.savez('leoS.npz',**LE)
ok=loc.P[Y]>=.45;anc=np.array([i in appr5.ANC for i in I]);J=appr5.J;bo=np.array([J[i]['s']=='boue' and bool(J[i]['eu']) for i in I]);k=appr5.K.index
def t(mod,tau):
    f=lambda A:sum(A[m] for m in mod)/len(mod)-tau*lf
    p=np.exp(f(R))*loc.P;o=p.argsort(1)[:,::-1];a=o[:,0]==Y;b=(o[:,:3]==Y[:,None]).any(1);l=f(LE);r=[]
    for q in(l[:3].mean(0),l[3:].mean(0)):z=np.exp(1.4*q)*loc.P;z/=z.sum();r.append((appr5.K[z.argmax()],round(float(z[k('sanglier')]),2)))
    print('+'.join(mod),tau,'anc %.3f %.3f'%(a[anc&ok].mean(),b[anc&ok].mean()),'neuf %.3f %.3f'%(a[~anc&ok].mean(),b[~anc&ok].mean()),'boueEU %.3f %.3f'%(a[bo&ok].mean(),b[bo&ok].mean()),{c[:5]:round(float(a[(Y==k(c))&bo].mean()),2) for c in('sanglier','chevreuil','cerf','renard','chien','chat','blaireau','loutre','lievre')},r,flush=True)
for mod in(['a5','b1','b2','b3'],['a5','b1','b3','ap4'],['a5','b1','b2','b3','ap4']):
    for tau in(0,.1,.2,.3,.45):t(mod,tau)
