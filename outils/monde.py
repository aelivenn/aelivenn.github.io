"""Le reste du monde : donnees/monde.json (espèces absentes de France, ou de la mer) et donnees/noms.json (autres noms français, pour la recherche)."""
import json,re,glob,sys,collections;sys.path.insert(0,'outils')
from groupes import groupe,G
W='/home/claude/travail/';K=json.load(open('donnees/catalogue.json'));gi={g:i for i,g in enumerate(K['g'])};ki={k:i for i,k in enumerate(K['k'])};C={r[0]:r for r in K['e']};OTE=set(json.load(open('donnees/groupes.json'))['ote'])
TX={}
for l in open(W+'plus/taxa.jsonl'):
    if l.endswith('\n'):t=json.loads(l);TX[t['i']]=t
PO={}
for l in open(W+'plus/portraits.jsonl'):
    if l.endswith('\n'):t=json.loads(l);PO[t['i']]=t
REF=set(json.load(open('outils/monde-refus.json')));INF=json.load(open(W+'plus/inf.json'))
TI={};IN={}
for f in glob.glob('donnees/textes/[m0-9]*.json'):
    if '/mg' in f:continue
    for i,t in json.load(open(f)).items():
        if t.get('t'):TI[int(i)]=t['t'];IN[int(i)]=t.get('intro','')
lat=lambda s:bool(re.match(r'^[A-Z][a-zë-]+( [a-zë-]+)?$',s))
def autres(i,la):
    """Les autres noms donnés dans la première phrase de l'article : « La Chouette lapone ou Chouette cendrée (Strix nebulosa) »."""
    x=IN.get(i,'')[:260];o=[TI.get(i,'')]
    m=re.match(r"^([^().;:]{3,110}?)\s*[(,]",x)
    if m and not re.search(r'\b(est|sont|un|une|genre|famille)\b',m[1]):o+=re.split(r',| ou encore | ou bien | ou | et ',m[1])
    for m in re.finditer(r"(?:appelée?|nommée?|dénommée?|connue? sous les? noms? de|surnommée?)s? (?:aussi |également |encore |communément |parfois |souvent |plus communément )*(?:les? |la |l['’]|une? )?([A-ZÀ-Ýa-zà-ÿ'’ -]{4,40}?)(?=[,.(;]| est | ou | en | par )",x):o.append(m[1])
    r=[]
    for n in o:
        n=re.sub(r"^\s*(?:les? |la |l['’]\s*|une? |des |aussi |encore )+",'',n.strip(),flags=re.I).strip(' «»"')
        n=re.sub(r'\s*\(.*','',n)
        if 3<len(n)<45 and len(n.split())<=6 and n!=la and not re.match(la.split()[0]+r'\b',n):r.append(n)
    return r
cle=lambda s:re.sub(r'[^a-z]','',__import__('unicodedata').normalize('NFD',s.lower()).encode('ascii','ignore').decode())
L=json.load(open(W+'monde-e.json'))+[r for r in json.load(open(W+'plus/listes.json')) if r[6]=='species' and not r[7]]
A={};E=[];S=collections.Counter();vu=set();MANQ=0
for r in L:
    i,la,fr,g=r[:4]
    if i in C or i in vu or i in OTE or i in REF and False:continue
    vu.add(i);t=TX.get(i)
    if not t:MANQ+=1
    an=[a for a in (t or {}).get('an',[]) if a[1]!='subphylum'];N={a[2] for a in (t or {}).get('an',[])}
    if 'Equidae' in N or la.startswith(('Equus ','Homo ')):continue
    p=PO.get(i);p=p['p'] if p and p['p'][0] not in REF else None;x=INF.get(str(i),[0,0,[],0]);plein=bool(p) and (x[0]>=140 or x[1]>=3 or g not in('Aves','Mammalia','Reptilia','Amphibia','Actinopterygii') and len(x)>4 and x[4])
    if g not in('Aves','Mammalia','Reptilia','Amphibia') and not plein:continue
    fr=fr or (t or {}).get('f') or 0
    if not fr or lat(fr) and fr==la:
        z=TI.get(i);fr=z if z and z!=la and not (lat(z) and len(z.split())==2 and z.split()[0]==la.split()[0]) and '(' not in z else 0
    for a in an:
        if str(a[0]) not in K['a']:A[a[0]]=[a[1][0],a[2],a[3] or 0]
    E.append([i,la,fr,gi[g],[a[0] for a in an] or r[4],r[5],groupe(g,la,N),[p[0],p[1],p[2].split(', some')[0][:60],ki[p[3]]] if p and plein else 0,' '.join(x[2]) or 0]);S[g,plein]+=1
E.sort(key=lambda r:-r[5]);json.dump({'a':A,'e':E},open('donnees/monde.json','w'),ensure_ascii=False,separators=(',',':'))
NO={}
for i,la,fr in [(r[0],r[1],r[2]) for r in K['e']]+[(r[0],r[1],r[2]) for r in E]:
    d={cle(fr or ''),cle(la)};o=[]
    for n in (TX.get(i) or {}).get('x',[])+autres(i,la)+(TX.get(i) or {}).get('s',[])[:3]:
        k=cle(n)
        if len(k)>2 and k not in d and '|' not in n:d.add(k);o.append(n)
    if o:NO[i]='|'.join(o[:8])
json.dump(NO,open('donnees/noms.json','w'),ensure_ascii=False,separators=(',',':'))
import os
print('sans relevé',MANQ,'| monde',len(E),dict(S));print('noms',len(NO),os.path.getsize('donnees/noms.json')/1e6,'monde',os.path.getsize('donnees/monde.json')/1e6)
n=collections.Counter(r[6] for r in E if r[7]);print({G[k][1]:v for k,v in n.items() if k>=0},n[-1])
for q in(19893,):0
for r in E:
    if r[1] in('Strix nebulosa','Bubo scandiacus','Amphiprion ocellaris'):print(r,NO.get(r[0]))
