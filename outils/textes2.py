import json,re,collections,os,random,shutil
C='cat/';T={**json.load(open(C+'pyrenees-atlantiques.json')),**json.load(open(C+'france.json'))};A=json.load(open(C+'ancetres.json'));O='/home/claude/aelivenn.github.io/donnees/'
best={}
for p in(0,1):
    for l in open(f'wiki{p}.jsonl'):
        d=json.loads(l);n=sum(len(x[2]) for x in d['s'])
        for m,s in d['c'].items():
            k=(s,n)
            if m not in best or k>best[m][0]: best[m]=(k,d)
P=[('danger',r'toxi|venin|venim|danger|morsure|piq[uû]re|poison|allerg|empoison|urticant'),('confusions',r'confusion|similaire|ressembl|proches?$|semblables|crit[eè]res de distinction'),('voix',r'voix|^cri|chant|vocal|communication|stridul'),
('nourriture',r'aliment|nourri|r[ée]gime|pr[ée]dat|proie|plantes? h[ôo]tes?|chasse aux|trophi'),('petits',r'reprod|nidif|cycle|ponte|d[ée]velopp|parade|florais|pollini|accouple|[ée]levage des|^nid|couv|chenille|chrysalide|larve|juv[ée]nil|long[ée]vit|gestation|ph[ée]nolog'),
('menaces',r'menace|protect|conserv|statut|pr[ée]serv|effectif|d[ée]clin|raret'),('habitat',r'habitat|r[ée]partition|distribution|milieu|biotope|[ée]colog|station|aire |en france|g[ée]ograph|europe'),
('reconnaitre',r'descri|morpholog|identific|caract|aspect|sporophore|appareil|d[ée]terminat|mensurat|plumage|pelage|taille|couleur|m[âa]le|femelle|adulte|chapeau|lames|^pied|chair|feuill|^fleur|^fruit|tige|[ée]corce|^port|imago|robe|anatom|dimorph|coquille|t[êe]te|corps|hym[ée]nium|^tronc|rameau|bourgeon|graine|inflores|microscop|sens$|physiolog'),
('vie',r'comport|mode de vie|biolog|[ée]tholog|m[œo]urs|migrat|vie sociale|activit|locomot|vol$|hivern|sociab|territo|hibern|p[ée]riode de vol')]
NON=re.compile(r'comestib|culinaire|gastronom|cuisine|utilisat|usage|p[êe]che$|chasse$|philat|culture|cultivar|composition|m[ée]dic|pharmac|synonym|taxono|taxin|syst[ée]mat|[ée]tymolog|d[ée]nominat|nom|classif|phylog|publicat|r[ée]f[ée]renc|bibliogr|liste|sous-esp|vari[ée]t|production|commerce|histor|symbol|h[ée]rald|mytholog|folklor|voir aussi|liens|galerie|source|note|calendrier|[ée]conom|jardin|litt[ée]rat|art$|cin[ée]ma|captivit|lutte|philatel|embl[èe]me',re.I)
P=[(k,re.compile(r,re.I)) for k,r in P]
MANGE=re.compile(r'comestib|consomm|cuisin|culinaire|gastronom|gustati|d[ée]licieu|se mange|mang[ée]e?s? (cru|cuit)|savoureu|apr[èe]s cuisson|go[ûu]t(eu|er)',re.I);CHASSE=re.compile(r'chass[ée]|gibier|braconn|p[êe]cheur|troph[ée]e|abattu',re.I)
def net(x):
    x=re.sub(r"(\b(?:[ldnsjmtcLDNSJMTC]|[Qq]u|[Jj]usqu|[Ll]orsqu|[Pp]uisqu)['’]) (?=\w)",r'\1',x);x=re.sub(r' ([,.)])',r'\1',x);x=re.sub(r'\( ','(',x);x=re.sub(r'\(\s*\)','',x);x=re.sub(r'\[\s*(réf\.[^\]]*|citation[^\]]*|\d+)\s*\]','',x);return re.sub(r'[ \t]{2,}',' ',x).strip()
def ph(x): return re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-ÝŒ«])',x)
def fais(d,flore):
    o=dict(t=d['t'],u=d['u'],d=(d.get('d') or '')[:10],intro='',p={});cle=None;par=collections.OrderedDict()
    for h,n,x in d['s']:
        x=net(x)
        if len(x)<3: continue
        S=ph(x)
        if flore: S=[s for s in S if not MANGE.search(s)]
        S=[s for s in S if not CHASSE.search(s)] if n=='Abstract' else S
        x=' '.join(S).strip()
        if not x: continue
        if n=='Abstract':
            if len(x)>45 or o['intro']: o['intro']+=(' ' if o['intro'] else '')+x
            continue
        if NON.search(n) and not re.search(r'toxi|statut de protection|menace',n,re.I): cle=None if h<=2 else cle;continue
        f=next((k for k,r in P if r.search(n)),None)
        if h<=2: cle=f
        k=f or (cle if h>2 else None)
        if not k: continue
        y=par.setdefault(k,[]);
        if h>2 and n and (not y or y[-1][0]!=n): y.append([n,x])
        elif y: y[-1][1]+='\n'+x
        else: y.append([n if h>2 else '',x])
    for k,y in par.items(): o['p'][k]='\n'.join((f'== {n}\n' if n and len(y)>1 else '')+x for n,x in y)[:9000]
    return o if o['intro'] or o['p'] else None
# chiffres lus dans le texte
N=r'(\d{1,4}(?:[,.]\d{1,2})?)';R=N+r'(?:\s*(?:mm|cm|m|g|kg))?\s*(?:à|-|–|et|/)\s*'+N+r'\s*(mm|cm|m|g|kg)\b';U=N+r'\s*(mm|cm|m|g|kg)\b'
def vals(m,sing=False):
    a,b,u=m
    try:
        x,y=float(a.replace(',','.')),float(b.replace(',','.'))
    except: return None
    if x<=0 or x>=y or y/x>25: return None
    return f"{a.replace('.',',')} à {b.replace('.',',')} {u}"
MO='janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[ûu]t|septembre|octobre|novembre|d[ée]cembre'
def chiffres(o,g):
    tx=o['intro']+' '+' '.join(o['p'].get(k,'') for k in('reconnaitre','petits','vie','habitat'));v=[]
    def c(l,rx,un):
        for m in re.finditer(rx+r'[^.;\d]{0,45}?'+R,tx,re.I):
            z=vals(m.groups()[-3:])
            if z and z.split()[-1] in un: v.append([l,z]);return
    if g in('Insecta',): c('Envergure',r'envergure',('mm','cm'));c('Longueur',r'(?:longueur|long de|mesure|mesurent|mesurant)',('mm','cm'))
    elif g=='Arachnida': c('Longueur',r'(?:longueur|mesure|mesurent|mesurant)',('mm','cm'))
    elif g=='Plantae': c('Hauteur',r'(?:hauteur|haute? de|mesurant|mesure|atteign\w+)',('cm','m'))
    elif g=='Fungi': c('Chapeau',r'chapeau',('cm','mm'));c('Pied',r'pied',('cm','mm'))
    elif g in('Aves','Mammalia','Reptilia','Amphibia'):
        c('Envergure',r'envergure',('cm','m')) if g=='Aves' or re.search('chauve',tx) else 0
        c('Longueur',r'(?:longueur|mesure|mesurent|long de|taille)',('cm','m','mm'));c('Poids',r'(?:p[èe]se|pesant|poids|masse)',('g','kg'))
    elif g=='Mollusca': c('Coquille',r'coquille',('mm','cm'))
    if g=='Plantae':
        m=re.search(r'(?:florais\w+|fleuri\w*|fleurs)[^.;]{0,60}?\b(?:de |d\'|en |entre )?('+MO+r')\s*(?:à|et|-|jusqu\'(?:à|en))\s*('+MO+r')\b',tx,re.I)
        if m: v.append(['Floraison',f'{m[1].lower()} à {m[2].lower()}'])
    if g=='Insecta':
        m=re.search(r'\b(?:vole|vol|adultes?|imagos?)[^.;]{0,60}?\b(?:de |d\'|entre )('+MO+r')\s*(?:à|et)\s*('+MO+r')\b',tx,re.I)
        if m: v.append(['Période de vol',f'{m[1].lower()} à {m[2].lower()}'])
    return v
SH=collections.defaultdict(dict);GR={};n=0;nf=0;V={};sans=[]
for i,t in T.items():
    if t['r']!='species': continue
    flore=t['g'] in('Plantae','Fungi')
    if t['l'] in best and (o:=fais(best[t['l']][1],flore)):
        c=chiffres(o,t['g']);
        if c: o['v']=c;V[t['l']]=c
        SH[int(i)%128][i]=o;n+=1
    else:
        an=[A[str(a)] for a in t['a'][:-1][::-1] if str(a) in A];r=None
        for a in an:
            if a[0] in('genus','family') and a[1] in best:
                if a[1] not in GR: GR[a[1]]=fais(best[a[1]][1],flore)
                if GR[a[1]]: r=[a[0],a[1]];break
        if r: SH[int(i)%128][i]={'g':r[1],'r':r[0]};nf+=1
        else: sans.append(t['l'])
shutil.rmtree(O+'textes',ignore_errors=True);os.makedirs(O+'textes')
for k,v in SH.items(): json.dump(v,open(O+f'textes/{k}.json','w'),ensure_ascii=False,separators=(',',':'))
GS=collections.defaultdict(dict)
for k,v in GR.items():
    if v:
        for q in list(v['p']):
            if q not in('reconnaitre','vie','nourriture','petits','habitat'): del v['p'][q]
            else: v['p'][q]=v['p'][q][:2500]
        GS[sum(map(ord,k))%32][k]=v
for k,v in GS.items(): json.dump(v,open(O+f'textes/g{k}.json','w'),ensure_ascii=False,separators=(',',':'))
print('espèces avec texte',n,'par genre ou famille',nf,'sans rien',len(sans),sans[:12]);print('groupes',len(GR),'poids',sum(os.path.getsize(O+'textes/'+f) for f in os.listdir(O+'textes'))/1e6)
print('chiffres lus',len(V));random.seed(4)
g={t['l']:t['g'] for t in T.values()}
for G in('Insecta','Plantae','Fungi','Aves','Arachnida','Mammalia'):
    L=[k for k in V if g[k]==G];print(G,len(L));[print('  ',k,V[k]) for k in random.sample(L,min(9,len(L)))]
x=SH[13695%128]['13695'];print(x['intro'][:400]);print({k:v[:160] for k,v in x['p'].items()})
