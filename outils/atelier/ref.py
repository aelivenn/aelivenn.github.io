import json,sys
W='/home/claude/travail/plus/';L=json.load(open(W+'pl.json'));R='/home/claude/aelivenn.github.io/outils/monde-refus.json';D=json.load(open(W+'regardes.json'));P={}
for l in open(W+'portraits.jsonl'):
    if l.endswith('\n'):x=json.loads(l);P[x['i']]=x
F=json.load(open(R));N=[P[L[int(k)]]['p'][0] for k in sys.argv[1].split()] if len(sys.argv)>1 else []
json.dump(sorted(set(F)|set(N)),open(R,'w'));json.dump(sorted(set(D)|set(L)),open(W+'regardes.json','w'));print(len(set(F)|set(N)),'refus',len(set(D)|set(L)),'regardés')
