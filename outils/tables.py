"""Écrit ia/table-vite.bin et ia/table-fin.bin : ce que l'outil photo sait de chaque espèce d'ici.
Empreintes : descriptions d'espèces publiées avec BioCLIP et BioCLIP 2 (TreeOfLife, Imageomics, licence MIT), retrouvées par le nom d'aujourd'hui ou un ancien nom.
À relancer dès que le catalogue change : outils/controle.py refuse une version où une espèce d'ici manque."""
import json,numpy as np,struct
import sys;RET=float(sys.argv[1]) if len(sys.argv)>1 else .88
T='/home/claude/travail/modele/';C=json.load(open('donnees/catalogue.json'))['e'];G=json.load(open('donnees/groupes.json'));N=json.load(open('donnees/noms.json'));K=json.load(open('/home/claude/travail/compte/cles.json'));OTE=set(G['ote']);nz=lambda X:X/np.maximum(np.linalg.norm(X,axis=-1,keepdims=True),1e-9)
ICI=[r for r in C if (r[6] or str(r[0]) in G['e']) and r[0] not in OTE]
def noms(r):return [r[1]]+[x for x in N.get(str(r[0]),'').split('|') if len(x.split())==2 and x.split()[1].islower()]+[(K.get(str(r[0])) or [0,0,''])[2] or '']
# moins : places déduites, un peu en retrait, pour ne pas passer devant une espèce bien connue
def ecrit(nom,d,moins=()):
    ids=sorted(d);X=nz(np.array([d[i] for i in ids],'f4'));X[[j for j,i in enumerate(ids) if i in moins]]*=RET;e=np.abs(X).max(1)/127;Q=np.round(X/e[:,None]).astype('i1');open(f'ia/table-{nom}.bin','wb').write(struct.pack('<II',len(ids),X.shape[1])+np.array(ids,'<u4').tobytes()+e.astype('<f4').tobytes()+Q.tobytes());m=[(r[6],r[2] or r[1]) for r in ICI if r[0] not in d];print(nom,len(ids),'sans empreinte',len(m),sorted(m,reverse=True)[:12]);return [r[0] for r in ICI if r[0] not in d]
# précis
I=np.load(T+'txt-ids.npy');M=np.load(T+'txt-M.npy',mmap_mode='r');t={int(i):np.array(M[j]) for j,i in enumerate(I) if np.isfinite(M[j]).all()};a=np.load(T+'ids.npy');m=np.load(T+'M.npy',mmap_mode='r');v={int(i):np.array(m[j]) for j,i in enumerate(a)};D={}
for r in ICI:
    i=r[0]
    if i in t:D[i]=nz(t[i]+.25*v[i]) if i in v else t[i]
    elif i in v:D[i]=v[i]
ko=ecrit('fin',D);DF=D
# rapide
J=json.load(open(T+'b1/t.json'));X=np.load(T+'b1/t.npy',mmap_mode='r');X=X.T if X.shape[0]==512 else X;P={}
for n,x in enumerate(J):
    if x[0][5] and x[0][6]:P.setdefault((x[0][5]+' '+x[0][6]).lower(),[]).append(n)
a=np.load(T+'b1/ids.npy');m=np.load(T+'b1/M.npy',mmap_mode='r');v={int(i):np.array(m[j]) for j,i in enumerate(a)};D={}
for r in ICI:
    i=r[0];p=next((P[o.lower()] for o in noms(r) if o.lower() in P),None);w=None
    if p:
        w=nz(np.asarray(X[p],'f4'));w=w[np.abs(w).sum(1)>.1];w=nz(w.mean(0)) if len(w) else None
    if w is not None:D[i]=nz(w+v[i]) if i in v else w
    elif i in v:D[i]=v[i]
# Les espèces que le rapide ne connaît pas : leur place est déduite de celle qu'elles ont chez le précis (régression sur les milliers d'espèces communes).
c=[i for i in D if i in DF];A=np.array([DF[i] for i in c],'f4');B=np.array([D[i] for i in c],'f4');ma=A.mean(0);mb=B.mean(0);r_=np.random.default_rng(0).permutation(len(c));h=r_[:800];g=r_[800:]
f=lambda z:np.linalg.solve((A[z]-ma).T@(A[z]-ma)+1.0*np.eye(A.shape[1]),(A[z]-ma).T@(B[z]-mb));W=f(g);p_=nz((A[h]-ma)@W+mb);print('déduites, contrôle : ressemblance',np.median((p_*nz(B[h])).sum(1)),'bon voisin',np.mean(((p_@nz(B).T).argmax(1)==h)));W=f(r_)
ded={i for i in DF if i not in D}
for i in ded:D[i]=nz((DF[i]-ma)@W+mb)
kv=ecrit('vite',D,ded);json.dump({'fin':ko,'vite':kv},open('outils/ia-inconnues.json','w'))
