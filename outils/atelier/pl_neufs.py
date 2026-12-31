import json,sys,numpy as np,planches
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));W=json.load(open(A+'monde.json'));R={r[0]:r for r in W['e']};R.update({r[0]:r for r in C['e']});V={'Aves','Mammalia','Reptilia','Amphibia','Actinopterygii'}
vu=set(json.load(open('vus.json'))) if len(sys.argv)>1 else set();L=[];T=[]
for l in open('neufs.jsonl'):
    j=json.loads(l);t=j['t']
    if t in vu or t not in R or C['g'][R[t][3]] not in V or not j['c']:continue
    c=j['c'][:3]
    T.append(t);vu.add(t);L+=[(x[0],x[1],(R[t][2] or R[t][1])[:17]+f' {x[5]}') for x in c]+[(c[0][0],c[0][1],'=')]*(3-len(c))
json.dump(sorted(vu),open('vus.json','w'));json.dump([T,L],open('pn.json','w'));print(len(T))
for k in range(0,len(L),108):planches.planche(L[k:k+108],f'pn{k//108}.jpg',12)
