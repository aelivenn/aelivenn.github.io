# Pose les photos vérifiées dans le catalogue et la liste du monde.
import json,collections
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));W=json.load(open(A+'monde.json'));V={'Aves','Mammalia','Reptilia','Amphibia','Actinopterygii'}
a1={t:s for t,s in json.load(open('a1.json'))};cv={int(k):v for k,v in json.load(open('choix_vert.json')).items()};c0={int(k):v for k,v in json.load(open('choix0.json')).items()};N={}
for f in('neufs.jsonl','neufs0.jsonl'):
    for l in open(f):
        j=json.loads(l);N.setdefault(j['t'],[]);N[j['t']]+=j['c']
c4={json.load(open('c4.json'))[n-1][0] for n in(2,13,20,28)};L4={}
for t,l in N.items():
    for c in l:
        if c[0] in c4:L4[t]=c
RET=json.load(open(A+'photos-retirees.json'));ret=set(RET);old={(a[0],a[1]):a[3] for a in map(json.loads,open('avis.jsonl'))};n=collections.Counter();sans=[]
for r in C['e']+W['e']:
    mo=len(r)==9;ip=7 if mo else 9;t=r[0]
    if t not in N and t not in c0:continue
    cur=r[ip][0] if r[ip] else 0;v=C['g'][r[3]] in V;c=None
    if t in L4:c=L4[t]
    elif t in c0:c=c0[t]
    elif v:
        if t not in cv:continue
        if cv[t]:c=next(x for x in N[t] if x[0]==cv[t])
        elif t not in a1:continue
    else:
        l=sorted(N[t],key=lambda x:(x[5],-(x[6] or 0)))
        if t in a1:c=l[0] if l else None
        elif l and l[0][5] and l[0][5]<=10 and (old.get((cur,t)) or 999)>l[0][5]*3:c=l[0]
        else:n['gardée']+=1;continue
    if c and c[0]==cur:continue
    if t in a1 or t in c0 or t in L4:ret.add(cur)
    r[ip]=[c[0],c[1],(c[2] or 'auteur non nommé')[:60],c[3]] if c else 0;n['posée' if c else 'sans photo']+=1
    if not c:sans.append(r[2] or r[1])
V2=json.load(open('vrais.json'));ret|={v[0][0] for v in V2};ret|=set(json.load(open('oter_oeil.json')));ret.discard(0)
use={r[9][0] for r in C['e'] if r[9]}|{r[7][0] for r in W['e'] if r[7]};bad=[r[1] for r in C['e'] if r[9] and r[9][0] in ret]+[r[1] for r in W['e'] if r[7] and r[7][0] in ret]
print(n,sans,'encore en service et retirées :',len(bad),bad[:20])
json.dump(C,open(A+'catalogue.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(W,open(A+'monde.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(sorted(ret),open(A+'photos-retirees.json','w'),separators=(',',':'));print(len(RET),len(ret))
