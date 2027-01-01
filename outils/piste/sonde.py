import numpy as np
class Sonde:
    def __init__(s,H=6,lr=2e-3,wd=.02,ep=25,ls=.1,drop=.3,seed=0):s.__dict__.update(locals())
    def prep(s,T):return ((T.astype('f4')-s.m)/s.e)
    def av(s,T):
        S=T@s.Q.T/s.r;S-=S.max(1,keepdims=True);A=np.exp(S);A/=A.sum(1,keepdims=True);Z=A.transpose(0,2,1)@T;return A,Z
    def fit(s,T,y,K,poids=None,cw=None,cible=None,log=None):
        r=np.random.default_rng(s.seed);N,_,d=T.shape;s.r=d**.5;sub=T[r.choice(N,min(N,1500),0)].astype('f4');s.m=sub.mean((0,1));s.e=sub.std((0,1))+1e-3
        s.Q=(r.standard_normal((s.H,d))*.02).astype('f4');s.W=np.zeros((s.H*d,K),'f4');s.b=np.zeros(K,'f4');P=[s.Q,s.W,s.b];M=[np.zeros_like(p) for p in P];U=[np.zeros_like(p) for p in P];t=0;B=64;tot=s.ep*(N//B)
        cw=np.ones(K,'f4') if cw is None else cw;poids=np.ones(N,'f4') if poids is None else poids
        for e in range(s.ep):
            o=r.permutation(N)
            for i in range(0,N-B+1,B):
                j=np.sort(o[i:i+B]);X=s.prep(T[j]);A,Z=s.av(X);z=Z.reshape(B,-1)/s.H;msk=(r.random(z.shape)>s.drop)/(1-s.drop);z=(z*msk).astype('f4');L=z@s.W+s.b;L-=L.max(1,keepdims=True);p=np.exp(L);p/=p.sum(1,keepdims=True)
                Y=np.full((B,K),s.ls/K,'f4') if cible is None else cible[y[j]].copy();Y[np.arange(B),y[j]]+=1-s.ls if cible is None else 0;w=(cw[y[j]]*poids[j])[:,None];G=(p-Y)*w/B
                dZ=((G@s.W.T)*msk/s.H).reshape(Z.shape).astype('f4');dA=X@dZ.transpose(0,2,1);dS=A*(dA-(A*dA).sum(1,keepdims=True));dQ=np.einsum('bth,btd->hd',dS,X)/s.r
                t+=1;lr=s.lr*min(1,t/100)*.5*(1+np.cos(np.pi*t/tot))
                for k,(pp,g) in enumerate(zip(P,(dQ,z.T@G,G.sum(0)))):
                    M[k]=.9*M[k]+.1*g;U[k]=.999*U[k]+.001*g*g;pp-=(lr*(M[k]/(1-.9**t)/(np.sqrt(U[k]/(1-.999**t))+1e-8)+(s.wd*pp if k==1 else 0))).astype('f4')
            if log:log(e)
        return s
    def proba(s,T):
        R=[]
        for i in range(0,len(T),128):
            _,Z=s.av(s.prep(T[i:i+128]));L=Z.reshape(len(Z),-1)/s.H@s.W+s.b;L-=L.max(1,keepdims=True);p=np.exp(L);R.append(p/p.sum(1,keepdims=True))
        return np.concatenate(R)
