import json
D='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(D+'catalogue.json'));M=json.load(open(D+'monde.json'));ok=set(r[9][0] for r in C['e'] if r[9])|set(r[7][0] for r in M['e'] if r[7])
try:ok|=set(p[0] for p in json.load(open('/home/claude/travail/cadre/dabord.json')))
except Exception:pass
o={}
for l in open('/home/claude/travail/cadre/c.jsonl'):
    i,b,R,a,bo=json.loads(l)
    if i in ok and b and a>.4 and not(b[0]<=1 and b[1]<=1 and b[2]>=99 and b[3]>=99):o[i]=b
json.dump(o,open(D+'cadre.json','w'),separators=(',',':'));print(len(o))
