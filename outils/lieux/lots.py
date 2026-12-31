# prépare le prochain lot de 24 espèces notées et jamais montrées
import json,os,sys,glob
vu=set()
for f in glob.glob('lieu/lot*.json'):vu|=set(json.load(open(f)))
if not vu:vu=set(z[0] for z in json.load(open('lieu/pl0.json')))
C={r[0]:r for r in json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'))['e']};O={i:k for k,i in enumerate(json.load(open('lieu/l1.json')))}
L=[json.loads(l) for l in open('lieu/note.jsonl')];g=set(sys.argv[2:]);n=[x[0] for x in L if x[0] not in vu and x[0] in O and sum(p[1]>.25 for p in x[1])>0 and (not g or C.get(x[0],[0]*4)[3] in map(int,g))];n.sort(key=lambda i:O[i])
json.dump(n[:24],open(f'lieu/lot{sys.argv[1]}.json','w'));print(len(n))
