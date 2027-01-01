import sys;N=sys.argv[1:];sys.argv=['x']
import appr5,numpy as np;from sonde import Sonde
def ch(n):
    f=np.load(f'mod-{n}.npz');m=Sonde(H=len(f['Q']));m.m,m.e,m.Q,m.W,m.b=[f[k] for k in('m','e','Q','W','b')];m.r=384**.5;return m
if __name__=='__main__':
    S=0
    for n in N:
        m=ch(n);I,Y,s=appr5.examen(m);appr5.note(I,Y,s,n);appr5.perso(m);S=S+s
    if len(N)>1:appr5.note(I,Y,S/len(N),'+'.join(N))
