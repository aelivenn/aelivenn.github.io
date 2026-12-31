import json,sys,os,collections;sys.path[:0]=['xc','cris'];from types_ import cat;from tri import juge
A='/home/claude/aelivenn.github.io/';G=json.load(open(A+'donnees/groupes.json'))['e'];M={}
for l in [*open('xc/meta.jsonl'),*open('xc/meta2.jsonl')]:
    r=json.loads(l)
    for x in r['l']:M[x[0]]=(r['t'],cat(x[1]),'-nd' in x[3])
P=collections.Counter(v[:2] for i,v in M.items() if v[1] and str(v[0]) in G);F=collections.Counter(M[int(f[2:-4])][:2] for f in os.listdir('xc/son') if int(f[2:-4]) in M)
L=[json.loads(l) for l in open('xc/ecoute.jsonl')];B=collections.Counter((x['t'],x['c']) for x in L if 'c' in x and not juge(x))
for t in 'chant appel vol alarme petit detresse parade tambour bec ailes'.split():
    k=[p for p in P if p[1]==t];print(t,'espèces possibles',len(k),'avec fichier',sum(F[p]>0 for p in k),'≥4',sum(F[p]>3 for p in k),'écoutées bonnes ≥1',sum(B[p]>0 for p in k),'≥2',sum(B[p]>1 for p in k))
print(len(L),collections.Counter(juge(x) or 'BON' for x in L))
