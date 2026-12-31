# planches avant | après : python3 beau/paires.py début fin numéro
import json,sys;sys.path.insert(0,'/home/claude/travail/beau')
from pl import planche
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));M=json.load(open(A+'monde.json'));P={r[0]:r[9] for r in C['e'] if r[9]}
for r in M['e']:
    if r[0] not in P and len(r)>7 and r[7]:P[r[0]]=r[7]
L=[json.loads(l) for l in open('beau/mieux.jsonl')];L=[x for x in L if x['c'] and x['t'] in P and P[x['t']][0]==x['av']]
import os;D=json.load(open('beau/choix_p.json')) if os.path.exists('beau/choix_p.json') else {};L=[x for x in L if str(x['av']) not in D]
a,b,n=map(int,sys.argv[1:]);Z=[]
for k,x in enumerate(L[a:b],a):
    Z+=[(x['av'],P[x['t']][1],f'{k} avant'),(x['c'][0][3],x['c'][0][4],f'{k} A'),(x['c'][1][3],x['c'][1][4],f'{k} B') if len(x['c'])>1 else (0,'jpg','-')]
print(len(L));planche(Z,f'pa{n}',128,15);json.dump([x['t'] for x in L],open('beau/paires_t.json','w')) if n==0 else None
