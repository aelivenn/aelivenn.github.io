import numpy as np,json
R='/home/claude/aelivenn.github.io/ia/';S=np.load('mod-sortes.npz');KS=json.load(open('K-sortes.json'));K=json.load(open('K.json'));lf=np.load('lf.npy');b=b'';J=[]
def met(z,noms,o=0):
    global b
    for k in('m','e','Q','W'):b+=z[k].astype('<f4').tobytes()
    b+=(z['b']-o).astype('<f4').tobytes();J.append({'noms':noms,'H':len(z['Q']),'d':384})
met(S,KS)
for n in('a5','b1','b2','b3'):met(np.load(f'mod-{n}.npz'),K,.1*lf)
open(R+'table-pas.bin','wb').write(b);json.dump(J,open(R+'pas.json','w'),separators=(',',':'));print(len(b))
