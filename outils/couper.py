"""Range les outils de reconnaissance sur l'adresse de l'appli, en morceaux de 8 Mo, et fabrique les tables d'espèces du département."""
import os,json,struct,numpy as np
W='/home/claude/travail/';P=8<<20;os.makedirs('ia',exist_ok=True);L={}
for nom,f in(('son',W+'birdnet/i8.onnx'),('vite',W+'modele/b1/i8.onnx'),('fin',W+'modele/int8.onnx')):
    b=open(f,'rb').read();n=-(-len(b)//P);L[nom]=[n,len(b)]
    for i in range(n):open(f'ia/{nom}-{i}.bin','wb').write(b[i*P:(i+1)*P])
D=json.load(open('donnees/groupes.json'))['e']
for nom,d in(('vite',W+'modele/b1/'),('fin',W+'modele/')):
    I=np.load(d+'ids.npy');M=np.load(d+'M.npy');k=[j for j,i in enumerate(I) if str(int(i)) in D];I=I[k].astype('<u4');M=M[k];q=np.abs(M).max(1);Q=np.round(M*127/q[:,None]).astype('i1')
    open(f'ia/table-{nom}.bin','wb').write(struct.pack('<II',len(I),M.shape[1])+I.tobytes()+(q/127).astype('<f4').tobytes()+Q.tobytes());print(nom,len(I),'espèces')
print(L)
