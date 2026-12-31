# note.py n "exceptions" : A par défaut, « 12B » ou « 12- » pour les autres
import json,sys,re
n=int(sys.argv[1]);Z=json.load(open(f'beau/pa{n}.json'));X=dict((int(a),b) for a,b in re.findall(r'(\d+)([ABC-])',sys.argv[2]));import os
F='beau/choix_p.json';D=json.load(open(F)) if os.path.exists(F) else {}
for k in range(0,len(Z),3):
    i=int(Z[k][2].split()[0]);c=X.get(i,'A');D[str(Z[k][0])]=None if c=='-' else Z[k+1+(c=='B')][0]
json.dump(D,open(F,'w'));print(len(D),sum(v is None for v in D.values()))
