"""Écrit ia/voix.bin : la deuxième oreille (grenouilles, grillons, cigales, mammifères). Les poids viennent de l'atelier travail/ :
voix.py (sons d'iNaturalist et empreintes BirdNET), fond.py (oiseaux et bruits), appr.py (apprentissage, essais croisés par observateur)."""
import numpy as np,json,struct,sys
z=np.load('/home/claude/travail/voix-poids.npz');W=z['W'];b=z['b'].astype('f4');N=[str(x) for x in z['N']];C={r[1]:r[0] for r in json.load(open('donnees/catalogue.json'))['e']}
SANS=set(sys.argv[1:]) # apprises pour ne pas confondre, mais jamais annoncées
ids=np.array([0 if n=='rien' or n in SANS else C[n] for n in N],'<u4');e=np.abs(W).max(1)/127;q=np.round(W/e[:,None]).astype('i1')
open('ia/voix.bin','wb').write(struct.pack('<II',len(N),W.shape[1])+ids.tobytes()+e.astype('<f4').tobytes()+b.astype('<f4').tobytes()+q.tobytes());print(len(N)-1-len(SANS),'espèces',[n for n in N[1:] if n not in SANS])
