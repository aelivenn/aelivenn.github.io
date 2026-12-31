"""donnees/silhouettes/<groupe>.json : un contour par espèce d'ici. Découpes faites par l'atelier (plus/faitsil.py, ISNet et U2-Net, licence Apache 2.0). Une découpe floue est remplacée par celle d'une proche parente."""
import json,os,collections,shutil
W='/home/claude/travail/plus/sil.jsonl';K=json.load(open('donnees/catalogue.json'));G=json.load(open('donnees/groupes.json'));S={}
REF=set(json.load(open('outils/silhouettes-refus.json'))) if os.path.exists('outils/silhouettes-refus.json') else set()
for l in open(W):
    if l.endswith('\n'):
        d=json.loads(l)
        if d['i'] not in S or d['s']>S[d['i']]['s']:S[d['i']]=d
par=collections.defaultdict(list)
for r in K['e']:
    k=G['e'].get(str(r[0]))
    if k is not None:par[k].append(r)
shutil.rmtree('donnees/silhouettes',ignore_errors=True);os.makedirs('donnees/silhouettes');n=collections.Counter()
for k,L in par.items():
    bon={r[0]:S[r[0]] for r in L if r[0] in S and S[r[0]]['s']>=(.38 if r[3]==8 else .5) and r[0] not in REF and 40<len(S[r[0]]['d'])<4000};o={}
    for r in L:
        if r[0] in bon:o[r[0]]=bon[r[0]]['d'];n['propre']+=1;continue
        ge=r[1].split()[0];c=[q for q in L if q[0] in bon and q[1].startswith(ge+' ')] or [q for q in L if q[0] in bon and q[4][-1:]==r[4][-1:]] or [q for q in L if q[0] in bon]
        if c:q=max(c,key=lambda q:bon[q[0]]['s']+(q[0]*7919%97+r[0]*31%97)%97/200);o[r[0]]=q[0];n['parente']+=1
        else:n['rien']+=1
    json.dump(o,open(f"donnees/silhouettes/{G['g'][k][1]}.json",'w'),separators=(',',':'))
print(dict(n),sum(os.path.getsize('donnees/silhouettes/'+f) for f in os.listdir('donnees/silhouettes'))/1e6,'Mo')
