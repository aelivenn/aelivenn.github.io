import json,collections,numpy as np
fus={'loup':'chien'}
A=json.load(open('jeu.json'));B=json.load(open('jeu2.json'))
r=np.random.default_rng(0);U=sorted({x['u'] for x in A});r.shuffle(U);exam=set(U[:len(U)//5]);vus=set(U)
X=[x for x in json.load(open('tr2-0.json'))+json.load(open('tr2-1.json'))]
neufs=sorted({x[3] for x in X}-vus);r.shuffle(neufs);exam2=set(neufs[:len(neufs)//10])
N=[]
for x in X:
    g=x[8];b,n=g.get('boue',0),g.get('neige',0)
    if b+n<.55:continue
    N.append(dict(c=x[0],t=x[1],o=x[2],u=x[3],eu=x[4],i=x[5],s='boue' if b>=n else 'neige',p=round(b+n,2)))
print(len(X),len(N),'examen',sum(x['u'] in exam|exam2 for x in N));c=collections.Counter(x['c'] for x in N);print(c)
json.dump(N,open('jeu3.json','w'));json.dump(sorted(int(u) for u in exam|exam2),open('exam.json','w'))
T=[x['i'] for x in N if x['u'] not in exam|exam2];E=[x['i'] for x in N if x['u'] in exam|exam2]
# au plus 2600 nouvelles par animal, la boue d'abord
by=collections.defaultdict(list)
for x in N:
    if x['u'] not in exam|exam2:by[x['c']].append(x)
T=[]
for c,l in by.items():l.sort(key=lambda x:(x['s']!='boue',-x['p']));T+=[x['i'] for x in l[:2600]]
r.shuffle(T);T=[int(i) for i in T];E=[int(i) for i in E]
old=[x['i'] for x in A if x['u'] in exam]
json.dump(T,open('t3-i.json','w'));json.dump(old+E,open('e3-i.json','w'));print('apprendre',len(T),'examen neuf',len(E),'ancien',len(old))
