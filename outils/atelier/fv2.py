import numpy as np,json
d=np.load('fondvide.npz');X,Y,G=d['X'],d['Y'],d['G'];u=np.unique(G);rng=np.random.default_rng(1);rng.shuffle(u);mu=X.mean(0)
def fit(X,Y,l=3e-3,n=300):
    w=np.zeros(X.shape[1],"f4");b=0.;c=np.where(Y>0,.5/Y.mean(),.5/(1-Y.mean()))
    for k in range(n):
        p=1/(1+np.exp(-(X@w*10+b)));g=(p-Y)*c;w-=(.6*(X.T@g*10/len(Y)+l*w)).astype("f4");b-=.6*g.mean()
    return w*10,b
R=[]
for f in range(3):
    T=np.isin(G,u[f::3]);w,b=fit(X[~T],Y[~T]);R.append((1/(1+np.exp(-(X[T]@w+b))),Y[T],G[T]))
p=np.concatenate([r[0] for r in R]);y=np.concatenate([r[1] for r in R]);g=np.concatenate([r[2] for r in R]);pay=np.char.startswith(g,'p')
for s in(.5,.7,.8,.9):print(s,'animaux gardés',round((p[y==1]>s).mean(),3),'paysages pris à tort',round((p[pay]>s).mean(),3),'plantes à tort',round((p[(y==0)&~pay]>s).mean(),3))
w,b=fit(X,Y);json.dump({'b':round(float(b),4),'w':[round(float(x),3) for x in w]},open('/home/claude/aelivenn.github.io/ia/animal.json','w'))
