import numpy as np,json,os
from sonde import Sonde
from appr3 import Pile,Vue,J,fus
R='/home/claude/aelivenn.github.io/ia/';P=Pile(['v0','v1','w0','v2']);c=np.array([fus.get(J[i]['c'],J[i]['c']) for i in P.I]);K=json.load(open('K.json'));y=np.array([K.index(x) for x in c]);n=np.bincount(y);cw=np.clip((n.mean()/n)**.5,.5,3).astype('f4')
m=Sonde(H=12,ep=14,drop=.5,wd=.05).fit(Vue(P,np.arange(len(y))),y,len(K),cw=cw);np.savez('mod-final.npz',m=m.m,e=m.e,Q=m.Q,W=m.W,b=m.b)
S=np.load('mod-sortes.npz');KS=json.load(open('K-sortes.json'));F=np.load('mod-final.npz');b=b''
for z in(S,F):
    for k in('m','e','Q','W','b'):b+=z[k].astype('<f4').tobytes()
open(R+'table-pas.bin','wb').write(b);json.dump([{'noms':KS,'H':6,'d':384},{'noms':K,'H':12,'d':384}],open(R+'pas.json','w'),separators=(',',':'))
d=open('m/dino-s8.onnx','rb').read();q=8<<20;n=-(-len(d)//q)
for i in range(n):open(R+f'pas-{i}.bin','wb').write(d[i*q:(i+1)*q])
print(n,len(d),len(b))
