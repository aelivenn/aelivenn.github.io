# python3 appr5.py nom H ep drop wd vues... : apprend sans les observateurs de l'examen, mesure sur les vues de l'appli
import numpy as np,json,sys,time,os
import appr3;from appr3 import Pile,Vue,J,fus
from sonde import Sonde
import loc
for x in json.load(open('jeu3.json')):J.setdefault(x['i'],x)
ex=set(json.load(open('exam.json')));K=json.load(open('K.json'));nK=len(K)
G=[loc.G[k] for k in K]
def cible(a=.84,b=.13):  # le reste se partage surtout entre animaux de même forme
    C=np.zeros((nK,nK),'f4')
    for i in range(nK):
        m=np.array([G[j]==G[i] and j!=i for j in range(nK)])
        if m.any():C[i,m]=b/m.sum()
        else:C[i,i]+=b
        C[i]+=(1-a-b)/nK;C[i,i]+=a
    return C
def charge(noms):
    P=Pile(noms);y=np.array([K.index(fus.get(J[i]['c'],J[i]['c'])) if fus.get(J[i]['c'],J[i]['c']) in K else -1 for i in P.I]);te=np.array([int(J[i]['u']) in ex for i in P.I]);return P,y,te
def examen(m,vues=('xe1','xe2','xc'),dit=True,sub='xe1'):
    L=[];I=None
    for v in vues:
        P,y,_=charge([v]);l=np.log(m.proba(Vue(P,np.arange(len(y))))+1e-7)
        if I is None:I=P.I;Y=y;S=l
        else:
            d=dict(zip(P.I,l));S=S+np.array([d.get(i,0*l[0]) for i in I])
    return I,Y,S/len(vues)
def note(I,Y,S,dit=''):
    p=np.exp(S-S.max(1,keepdims=True))*loc.P;p/=p.sum(1,keepdims=True);o=p.argsort(1)[:,::-1];g=np.array([G[a]==G[b] for a,b in zip(o[:,0],Y)]);old=np.array([i in ANC for i in I]);bo=np.array([J[i]['s']=='boue' for i in I]);eu=np.array([bool(J[i]['eu']) for i in I]);ok=(loc.P[Y]>=.45)&(Y>=0);t1=o[:,0]==Y;t3=(o[:,:3]==Y[:,None]).any(1);c=p.max(1)
    for n,q in (('ancien examen',old&ok),('neuf',~old&ok),('boue Europe',bo&eu&ok)):print(dit,n,q.sum(),'1er %.3f 3 %.3f forme %.3f'%(t1[q].mean(),t3[q].mean(),g[q].mean()),[(s,round(float((c[q]>=s).mean()),2),round(float(t1[q&(c>=s)].mean()),2)) for s in(.3,.5,.7)],flush=True)
    for k in('sanglier','chevreuil','cerf','renard','chien','chat','blaireau','loutre','lapin','lievre'):
        q=(Y==K.index(k))&bo
        if q.sum():print('   ',k,q.sum(),'%.2f %.2f'%(t1[q].mean(),t3[q].mean()),[K[j] for j in np.bincount(o[q,0],minlength=nK).argsort()[::-1][:3]],flush=True)
ANC=set(json.load(open('jeu-i.json')))
def perso(m):
    if not os.path.exists('leo.npz'):
        import sys as s;a=s.argv;s.argv=['x','0','1','0','x','x'];from jetons import jet;from essai import rogne;from PIL import Image;s.argv=a;D=[]
        def entier(im,z):
            w,h=im.size;M=int(max(w,h)*z);c=Image.new('RGB',(M,M),tuple(int(x) for x in np.asarray(im.resize((1,1),Image.BOX)).reshape(3)));c.paste(im,((M-w)//2,(M-h)//2));return c.resize((336,336),Image.BICUBIC)
        for f in('/mnt/user-data/uploads/d16625c7-image.jpg','/tmp/sanglier-leo.jpg'):
            im=rogne(Image.open(f).convert('RGB'));w,h=im.size;n=min(w,h);D+=[jet(entier(im,1)),jet(entier(im,1.2)),jet(im.resize((336,336),Image.BICUBIC,box=((w-n)/2,(h-n)/2,(w+n)/2,(h+n)/2)))]
        np.savez('leo.npz',D=np.array(D).astype('f2'))
    l=np.log(m.proba(np.load('leo.npz')['D'])+1e-7)
    for n,q in(('sa photo',l[:3].mean(0)),('capture',l[3:].mean(0))):
        p=np.exp(q)*loc.P;p/=p.sum();print(n,[(K[j],round(float(p[j]),2)) for j in p.argsort()[::-1][:5]],flush=True)
if __name__=='__main__':
    nom,H,ep,dr,wd=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]);P,y,te=charge(sys.argv[6].split(','));tr=np.where(~te&(y>=0))[0];n=np.bincount(y[tr],minlength=nK);cw=np.clip((np.median(n)/np.maximum(n,1))**.5,.35,3).astype('f4');print(len(tr),dict(zip(K,n)),flush=True);t=time.time()
    gr=int(sys.argv[7]) if len(sys.argv)>7 else 0;ex_=float(sys.argv[8]) if len(sys.argv)>8 else .5;cw=np.clip((np.median(n)/np.maximum(n,1))**ex_,.35,3).astype('f4');m=Sonde(H=H,ep=ep,drop=dr,wd=wd,seed=gr).fit(Vue(P,tr),y[tr],nK,cw=cw,cible=cible(),log=lambda e:print('tour',e,round(time.time()-t),flush=True));np.savez(f'mod-{nom}.npz',m=m.m,e=m.e,Q=m.Q,W=m.W,b=m.b);perso(m)
    if 0:note(*examen(m),dit=nom)
