import json,numpy as np,struct,sys
R='/home/claude/aelivenn.github.io/';CC=json.load(open(R+'donnees/catalogue.json'));C={r[0]:r for r in CC['e']};L=json.load(open('L.json'));FL={'Plantae','Fungi','Chromista','Protozoa'};nz=lambda X:X/np.linalg.norm(X,axis=-1,keepdims=True)
def tab(f):
    b=open(f,'rb').read();k,d=struct.unpack('<II',b[:8]);i=np.frombuffer(b[8:8+4*k],'<u4');e=np.frombuffer(b[8+4*k:8+8*k],'<f4');return i,np.frombuffer(b[8+8*k:],'i1').reshape(k,d)*e[:,None]
def note(q,f,T,vues=(0,1),al=.7,be=1.5,dit=True,nom=''):
    z=np.load(f'emb-{q}.npz');E=nz(z['E'][:,list(vues)].mean(1));I=z['I'];ids,X=tab(f);k=np.array([i in C for i in ids]);ids=ids[k];X=X[k];n=np.array([C[i][6] for i in ids],'f4');mk=np.array([C[i][7] for i in ids]);fl=np.array([CC['g'][C[i][3]] in FL for i in ids]);R1=R3=N=0;P=[];con=0;par={}
    for e,j in zip(E,I):
        x=L[j]
        if x['i'] not in C or C[x['i']][6]==0:continue
        F=x['g'] in FL;s=(100*X@e+al*np.log(n+1)+be*((mk>>(x['m']-1))&1))/T;s[fl!=F]=-1e9;o=s.argsort()[::-1];p=np.exp(s-s[o[0]]);p/=p.sum();N+=1;ok=ids[o[0]]==x['i'];R1+=ok;t=x['i'] in ids[o[:3]];R3+=t;con+=x['i'] in ids;P.append((p[o[0]],ok));a=par.setdefault(x['g'],[0,0,0]);a[0]+=1;a[1]+=ok;a[2]+=t
    P=np.array(P);print(f'{nom:28s} {N} photos, connues {con}, 1er {R1/N:.3f}  3 {R3/N:.3f}  annoncé {P[:,0].mean():.2f} ',[(lo,int(((P[:,0]>=lo)&(P[:,0]<hi)).sum()),round(float(P[(P[:,0]>=lo)&(P[:,0]<hi),1].mean()),2)) for lo,hi in((0,.5),(.5,.75),(.75,.9),(.9,1.01)) if ((P[:,0]>=lo)&(P[:,0]<hi)).any()])
    if dit:print('   ',{g:(a[0],round(a[1]/a[0],2),round(a[2]/a[0],2)) for g,a in par.items()})
