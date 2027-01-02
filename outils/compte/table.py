# Table finale des clés GBIF : sur[] = toutes les espèces ; donnees/cles-gbif.json = seulement celles où GBIF se trompe seul
import json,collections,re
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));M=json.load(open(A+'monde.json'));K=json.load(open('cles.json'));J=json.load(open('juste.json'));S=json.load(open('syn.json'));F=json.load(open('m-fr.json'))
N={str(r[0]):r for r in C['e']+M['e']};MAIN={'Didymium spongiosum':5425955,'Aster bellidiastrum':4251552}
rac=lambda n:re.sub(r'(ius|ium|ia|us|um|is|e|a|i|ii|er|ra|rum)$','',n.split()[1])[:6]
T={};X={};non=[]
pris={k[0] for i,k in K.items() if k[1]=='EXACT'}
for i,r in N.items():
    k,t,_=K[i];j=(J.get(i) or [0,[]])[1]
    if j:v=j[0][0]
    elif t!='HIGHERRANK':v=k
    else:
        l=[c for c in S.get(i,[]) if c[1] and c[2] and c[0] not in pris and rac(c[1])==rac(r[1])]
        v=MAIN.get(r[1]) or (l[0][0] if l else 0)
        if not v:non.append((r[1],r[5],[(c[1],c[2]) for c in S.get(i,[])[:2]]))
    T[i]=v
    if t=='HIGHERRANK' or v!=k:X[i]=v
AU=json.load(open('autres.json'))
for i,l in AU.items():X[i]=([T[i]] if T[i] else [])+l if T[i] or len(l)>1 else l[0]
json.dump(T,open('sur.json','w'));json.dump(X,open(A+'cles-gbif.json','w'),separators=(',',':'))
fr={str(r[0]) for r in C['e']};print(len(X),'inconnues',len(non),'dont France',sum(1 for i,v in T.items() if not v and i in fr));print([x for x in non if x[1]][:40])
c=collections.defaultdict(list)
for i,v in T.items():
    if v:c[v].append(i)
d=[[N[i][1] for i in l] for l in c.values() if len(l)>1];print('partagées',len(d),sum(any(i in fr for i in l) for l in c.values() if len(l)>1))
json.dump({i:[N[j][1] for j in l if j!=i] for l in c.values() if len(l)>1 for i in l},open(A+'cles-reunies.json','w'),ensure_ascii=False,separators=(',',':'))
#print('France sans compte',[(N[i][1],N[i][5]) for i in fr if T[i] and str(T[i]) not in F][:60],sum(1 for i in fr if T[i] and str(T[i]) not in F))
