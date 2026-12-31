import json
R='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(R+'catalogue.json'));M=json.load(open(R+'monde.json'));D=json.load(open('beau/choix_p.json'));RET=json.load(open(R+'photos-retirees.json'));L={x['t']:x for x in map(json.loads,open('beau/mieux.jsonl'))}
print(type(RET),M.get('k')==C['k'],list(M))
a=b=0;S=set(RET)
for E,k in((C['e'],9),(M['e'],7)):
    for r in E:
        x=L.get(r[0])
        if not x or len(r)<=k or not r[k] or r[k][0]!=x['av']:continue
        c=D.get(str(x['av']))
        if not c:continue
        n=next(y for y in x['c'] if y[3]==c);r[k]=[n[3],n[4],n[5],n[6]];S.add(x['av']);S.discard(n[3]);a+=1
json.dump(sorted(S),open(R+'photos-retirees.json','w'),separators=(',',':'))
for n,d in(('catalogue',C),('monde',M)):json.dump(d,open(R+n+'.json','w'),ensure_ascii=False,separators=(',',':'))
print('remplacées',a,'retirées',len(S))
