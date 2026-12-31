# choix.py n "0:1n 2:3w …" : espèce k, photo j, sorte
import json,sys,os
n=sys.argv[1];Z=json.load(open(f'lieu/pl{n}.json'));F='lieu/choix.json';D=json.load(open(F)) if os.path.exists(F) else {}
for x in sys.argv[2].split():
    k,v=x.split(':');i,ph=Z[int(k)];p=ph[int(v[0])-1];D[str(i)]=[v[1] if len(v)>1 else 'n',*p[:5]]
json.dump(D,open(F,'w'),ensure_ascii=False);print(len(D))
