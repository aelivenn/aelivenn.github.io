"""Textes, chiffres et modes de vie des espèces du monde, tirés du même article de Wikipédia et des mêmes bases que ceux de la France. Rangés à part (textes/m*.json)."""
import json,collections,re,os,sys,glob
W='/home/claude/travail/';O='donnees/'
src=open('outils/textes2.py').read();a=src.index('P=[(');b=src.index('SH=collections');exec(src[a:b])
best={}
for f in sorted(glob.glob(W+'plus/wiki[01].jsonl')):
    for l in open(f):
        d=json.loads(l);n=sum(len(x[2]) for x in d['s'])
        for m,s in d['c'].items():
            if m not in best or (s,n)>best[m][0]:best[m]=((s,n),d)
E=[(r[0],r[1],r[3]) for r in json.load(open(W+'monde-e.json'))]+[(r[0],r[1],r[3]) for r in json.load(open(W+'plus/listes.json')) if r[6]=='species']
C={r[0] for r in json.load(open(O+'catalogue.json'))['e']};E=[e for e in E if e[0] not in C]
# chiffres : même calcul que mesures.py, avec les noms du monde
m=open('outils/mesures.py').read().replace("noms={t['l']","noms=NOMS or {t['l']",1);m=m[:m.index("json.dump({'s':SRC")];g=dict(NOMS={e[1] for e in E},__name__='m');exec(m,g);ME=g['R']
SH=collections.defaultdict(dict);GR={};S=collections.Counter();INF={}
for i,l,gr in E:
    o=None
    if l in best and re.match(r'^[A-Z][a-zë-]+ [a-zë-]+$',l) and (o:=fais(best[l][1],True)):
        c=chiffres(o,gr);o.update({'v':c} if c else {});S[gr,'texte']+=1
    else:
        ge=l.split()[0]
        if ge in best:
            if ge not in GR:
                GR[ge]=fais(best[ge][1],True)
                if GR[ge]:GR[ge]['p']={q:v[:2500] for q,v in GR[ge]['p'].items() if q in('reconnaitre','vie','nourriture','petits','habitat')}
            if GR[ge]:o={'g':ge,'r':'genus'};S[gr,'genre']+=1
    x=ME.get(l)
    if x:o=o or {};o['me']=x;S[gr,'chiffres']+=1
    if o:SH[i%256][i]=o
    INF[i]=[len((o or {}).get('intro','')) + sum(len(v) for v in (o or {}).get('p',{}).values()),len((x or {}).get('v',[])),(x or {}).get('t',[]),(best[l][1]['t'] if l in best and o and 'intro' in o else 0),int(bool(o and o.get('g') and len(GR[o['g']].get('intro',''))+sum(len(v) for v in GR[o['g']]['p'].values())>=250))]
for f in glob.glob(O+'textes/m*.json'):os.remove(f)
for k,v in SH.items():json.dump(v,open(O+f'textes/m{k}.json','w'),ensure_ascii=False,separators=(',',':'))
GS=collections.defaultdict(dict)
for k,v in GR.items():
    if v:GS[sum(map(ord,k))%32][k]=v
for k,v in GS.items():json.dump(v,open(O+f'textes/mg{k}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(INF,open(W+'plus/inf.json','w'),ensure_ascii=False)
n=collections.Counter(e[2] for e in E);[print(k,n[k],{q:S[k,q] for q in('texte','genre','chiffres')}) for k in n]
print(sum(os.path.getsize(f) for f in glob.glob(O+'textes/m*.json'))/1e6,'Mo');x=next(v for q in SH.values() for i,v in q.items() if v.get('t')=='Chouette lapone');print(x['intro'][:500],x['p'].keys(),x.get('me'))
