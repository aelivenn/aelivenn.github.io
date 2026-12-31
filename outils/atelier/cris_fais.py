# Écrit donnees/sons.json : pour chaque espèce, seulement des enregistrements contrôlés, les meilleurs d'abord, avec un exemple de chaque type de cri quand il existe.
import json,glob,os,re,collections,sys
sys.path.insert(0,'/home/claude/travail/cris');sys.path.insert(0,'/home/claude/travail')
from tri import juge,note,I;from crisapp import etiq
R='/home/claude/aelivenn.github.io/';W='/home/claude/travail/cris/';C=json.load(open(R+'donnees/catalogue.json'));X={}
for f in('audit.jsonl','plus.jsonl','plus2.jsonl'):
    if os.path.exists(W+f):
        for l in open(W+f):
            x=json.loads(l)
            if 'ko' not in x or x['i'] not in X:X[x['i']]=x
M={}
for p in glob.glob(R+'donnees/fiches/[0-9]*.json'):
    for s in (json.load(open(p)).get('sons') or {}).get('liste',[]):M[str(s['i'])]={k:s.get(k) for k in('i','f','loc','q','k','o','d','n')}
for t,u,q,k,*o in json.load(open(R+'donnees/jeux.json'))['sons']:
    i=u.split('/')[-1].split('.')[0]
    if i not in M:M[i]={'i':int(i) if i.isdigit() else i,'loc':u,'q':q,'k':k,'o':o[0] if o else None}
for pm in ('plus_m.json','plus2_m.json'):
  if os.path.exists(W+pm):
    for i,s in json.load(open(W+pm)).items():
        if i not in M or not M[i].get('n') and s.get('n'):M[i]={**M.get(i,{}),**{k:s.get(k) for k in('i','f','q','k','o','d','n')}}
D=collections.defaultdict(list);non=collections.Counter()
for i,x in X.items():
    j=juge(x)
    if j or i not in M:non[j]+=1;continue
    D[x['t']].append((note(x),i))
# Sons de Xeno-canto (étiquette de l'auteur) : deux par type au plus, extraits de 14 s dans l'appli.
XC=collections.defaultdict(lambda:collections.defaultdict(list))
if os.path.exists('/home/claude/travail/xc/ecoute.jsonl'):
    sys.path.insert(0,'/home/claude/travail/xc');from ajoute import charge;charge(XC,juge,note,R)
S={};typ=collections.Counter()
for t in {x['t'] for x in X.values()}|set(XC):
    L=sorted(D.get(t,[]),reverse=True);T={}
    for n,i in L:
        e=etiq(M[i].get('n') or '',True)
        if e and e not in T:T[e]=i
    g=list(T.values());typ.update(T.keys());aut=collections.Counter()
    for n,i in L:
        if len(g)>=12:break
        if i in g or aut[M[i].get('q')]>=3:continue
        aut[M[i].get('q')]+=1;g.append(i)
    # pas plus de douze, un de chaque type d'abord, puis les plus propres
    o=[]
    for i in sorted(g,key=lambda i:(i not in T.values(),-next(n for n,j in L if j==i))):
        s={k:v for k,v in M[i].items() if v is not None};
        if s.get('n'):s['n']=s['n'][:120]
        o.append(s)
    ORD=['chant','appel','vol','alarme','petit','tambour','parade','detresse','bec','ailes'];b=[s for r in (0,1) for k in ORD for s in XC[t][k][r:r+1]] if t in XC else []
    if b:
        d={s['t'] for s in b};o=b+[s for s in o if etiq(s.get('n') or '',True) not in d or len(b)<6];o=o[:14]
    S[t]=o
json.dump(S,open(R+'donnees/sons.json','w'),ensure_ascii=False,separators=(',',':'))
print('écartés',non,'\nespèces',len(S),'avec son',sum(bool(v) for v in S.values()),'sons',sum(map(len,S.values())),'types',typ,os.path.getsize(R+'donnees/sons.json')//1000,'ko');print('sans rien',[I[t][0] for t in S if not S[t]][:60])
# jeux : seulement des sons contrôlés
J=json.load(open(R+'donnees/jeux.json'));ok={s.get('loc') for v in S.values() for s in v};n=len(J['sons']);vus={i for i in X};J['sons']=[s for s in J['sons'] if s[1] in ok or s[1].split('/')[-1].split('.')[0] not in vus];print('jeux',n,'->',len(J['sons']));json.dump(J,open(R+'donnees/jeux.json','w'),ensure_ascii=False,separators=(',',':'))
