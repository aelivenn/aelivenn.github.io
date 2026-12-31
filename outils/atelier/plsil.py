import json,sys,cv2,numpy as np
G=json.load(open('/home/claude/aelivenn.github.io/donnees/groupes.json'));L=[json.loads(l) for l in open('plus/sil.jsonl') if l.endswith('\n')];s0=int(sys.argv[1]);n=170;L=L[s0:s0+n];c=17;t=84;P=np.full(((len(L)-1)//c+1)*t*0+1 and ((((len(L)-1)//c+1)*t,c*t)),255,'u1')
for k,x in enumerate(L):
    y0,x0=k//c*t,k%c*t;q=[np.array([[int(v) for v in p.split(',')] for p in z.split(' ')])*78//200 for z in x['d'].replace('M','').split('Z') if z];m=np.full((t,t),255,'u1')
    if q:cv2.fillPoly(m,q,90)
    cv2.putText(m,f"{k} {x['s']}",(1,82),0,.3,0);P[y0:y0+t,x0:x0+t]=m
cv2.imwrite('plus/sil.png',P);json.dump([x['i'] for x in L],open('plus/sil-pl.json','w'));print(len(L))
