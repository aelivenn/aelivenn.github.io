# donnees/banque.json : combien d'enregistrements européens de chaque type existent sur Xeno-canto, par espèce (d'après GBIF).
import json,sys,collections,re;sys.path.insert(0,'/home/claude/travail/xc');from types_ import INV
A={'feeding buzz':'chasse','echolocation':'sonar','social call':'social','advertisement call':'nuptial','territorial call':'territoire','calling song':'nuptial','courtship song':'cour','rivalry song':'rival','release call':'relache','distress call':'detresse','amplectant call':'nuptial','stridulation':'chant'}
O={};T=collections.Counter();X=collections.Counter()
def lis():
    for f,av in(('meta.jsonl',1),('meta2.jsonl',1),('meta3.jsonl',0)):
        for l in open('/home/claude/travail/xc/'+f):yield av,json.loads(l)
for av,r in lis():
    if not r['l']:continue
    n=collections.Counter()
    for x in r['l']:
        for p in {(INV if av else {**INV,**A}).get(b.strip().lower()) or X.update([b.strip().lower()]) for b in re.split('[,;]',x[1])}:
            if p:n[p]+=1
    if n:O[r['t']]=[r['lat'],dict(n.most_common())];T.update(n)
if __name__=='__main__':
    json.dump(O,open('/home/claude/aelivenn.github.io/donnees/banque.json','w'),ensure_ascii=False,separators=(',',':'));print(len(O),T);print(X.most_common(50))
