#!/usr/bin/env python3
"""« Vérifie tout » : le contrôle complet, à lancer avant chaque sortie et quand on le demande.
   python3 outils/controle.py            contrôle des données (quelques secondes)
   python3 outils/controle.py --direct N compare en plus N espèces tirées au sort avec la base en direct
Sort avec 1 s'il reste une erreur : dans ce cas, pas de mise en ligne."""
import json,sys,os,re,collections,random,subprocess,urllib.parse as q
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(R);J=lambda f,d=None:json.load(open('donnees/'+f)) if os.path.exists('donnees/'+f) else d
C=J('catalogue.json');M=J('monde.json');G=J('groupes.json');S=J('sons.json');MS=J('mesures.json')['e'];RET=set(J('photos-retirees.json'));CL={r[0]:r for r in C['e']};MO={r[0]:r for r in M['e']};A={**C['a'],**M['a']}
MER={49315,468044,50968,209233} # espèces de mer suivies par app/eau.js et les leçons
ERR=collections.OrderedDict();AVIS=collections.OrderedDict()
def err(t,x):ERR.setdefault(t,[]).append(x)
def avis(t,x):AVIS.setdefault(t,[]).append(x)
nom=lambda r:r[2] or r[1];g=lambda r:C['g'][r[3]];bete=lambda r:g(r) not in('Plantae','Fungi','Chromista','Protozoa');vert=lambda r:g(r) in('Aves','Mammalia','Reptilia','Amphibia')
ICI={r[0] for r in C['e'] if r[6] or str(r[0]) in G['e']}
# 1. Chiffres
for r in C['e']:
    if r[6]>r[5] and r[5]:err('plus d’observations ici qu’en France',(nom(r),r[6],r[5]))
    if not r[5]:avis('France : aucune observation depuis 2010',nom(r))
# 2. Mois
    if r[6]>=12 and not r[7]:err('des observations ici mais aucun mois',nom(r))
    if r[5]>=12 and not r[8]:err('des observations en France mais aucun mois',nom(r))
    if r[6] and (r[7]|r[7]>>12)&4095&~((r[8]|r[8]>>12)&4095):err('un mois d’ici absent de la France',nom(r))
for r in M['e']:
    if len(r)<10:avis('monde : pas encore de mois ni de compte commun',nom(r))
    elif r[5]>=12 and not r[9]:err('monde : des observations mais aucun mois',nom(r))
for f in os.listdir('donnees/fiches'):
    if not f[0].isdigit():continue
    d=json.load(open('donnees/fiches/'+f));r=CL.get(d['i']) or MO.get(d['i']);b=d.get('gbif')
    if not r:
        if d['i'] not in MER:err('fiche prête sans espèce',d['l'])
        continue
    if not b:err('fiche prête sans mois',d['l']);continue
    m=b['fr']['m'];t=sum(1<<i for i,x in enumerate(m) if x)
    if d['i'] in CL and sum(m)>=200 and bin(t^((r[8]|r[8]>>12)&4095)).count('1')>1:err('mois de la fiche ≠ mois de la liste',(nom(r),bin(t),bin(r[8])))
    if d['i'] in CL and r[5] and abs(b['fr']['n']-r[5])>max(5,r[5]*.03):err('total de la fiche ≠ total de la liste',(nom(r),b['fr']['n'],r[5]))
    if sum(1 for x in b['monde']['m'] if x)<12:avis('fiche prête : moins de 12 mois renseignés dans le monde',nom(r))
# 3. Photos
gal={}
for i in range(128):
    for k,v in (J(f'galeries/{i}.json',{}) or {}).items():gal[int(k)]=v
ph=collections.Counter()
for r,c in [(r,9) for r in C['e']]+[(r,7) for r in M['e']]:
    p=r[c] if len(r)>c else None;n=len({x[0] for x in gal.get(r[0],[])}|({p[0]} if p else set()));ph[min(n,10)]+=1
    if not p:avis(('ici : ' if r[0] in ICI else '')+'aucune photo libre',nom(r))
    elif p[0] in RET:err('photo de profil retirée encore affichée',nom(r))
    for x in gal.get(r[0],[]):
        if x[0] in RET:err('photo retirée encore dans une galerie',nom(r))
    if n<3 and r[0] in ICI:avis('ici : moins de 3 photos',nom(r))
# 4. Sons
VX={}
F='/home/claude/travail/birdnet/voix.jsonl'
if os.path.exists(F):
    for l in open(F):x=json.loads(l);VX[x[0]]=x
ns=0
for i,l in S.items():
    if int(i) not in CL and int(i) not in MO:
        if int(i) not in MER:err('son sans espèce',i)
        continue
    for x in l:
        ns+=1
        if 'loc' in x and not os.path.exists(x['loc']):err('fichier son manquant',x['loc'])
        if not x.get('q') or not x.get('k'):err('son sans auteur ou licence',(i,x['i']))
        v=VX.get(str(x['i']))
        if not v:avis('son pas encore écouté',x['i']);continue
        if isinstance(v[2],str):avis('son illisible',(i,x['i'],v[2]))
        elif v[2]>=.1:err('voix humaine dans un son',(nom((CL.get(int(i)) or MO[int(i)])),x['i'],v[2]))
# 5. Informations
for r in C['e']+M['e']:
    if not vert(r) or r[0] not in ICI:continue
    v=' '.join(x[0] for x in MS.get(r[1],{}).get('v',[]))
    if not re.search('Longueur|Taille|Envergure|Hauteur',v):avis('ici : vertébré sans taille',nom(r))
    if not re.search('Poids|Masse',v):avis('ici : vertébré sans poids',nom(r))
# 6. Rangement
ids={str(k) for k in G['e']};K=G['g'];vus=collections.Counter(G['e'].values())
for k in vus:
    if not 0<=k<len(K):err('groupe inconnu',k)
for r in C['e']:
    if str(r[0]) in G['e'] and K[G['e'][str(r[0])]][0]!=g(r) and not (g(r),K[G['e'][str(r[0])]][0]) in():avis('groupe d’une autre classe',(nom(r),g(r),K[G['e'][str(r[0])]][2]))
    if r[6] and str(r[0]) not in G['e'] and not r[1] in('Equus caballus',):avis('notée ici mais dans aucune catégorie',nom(r))
for r in C['e']+M['e']:
    if any(A.get(str(a),['',''])[1]=='Equidae' for a in r[4]):err('cheval',nom(r))
d=collections.Counter(r[1] for r in C['e']+M['e'])
for k,n in d.items():
    if n>1:err('espèce en double',k)
# 7. L'outil photo connaît-il toutes les espèces d'ici ?
import struct
ok_=json.load(open('outils/ia-inconnues.json'));OT=set(G['ote'])
for t in('fin','vite'):
    b=open(f'ia/table-{t}.bin','rb').read();k=struct.unpack('<I',b[:4])[0];I_=set(struct.unpack(f'<{k}I',b[8:8+4*k]));m=[r for r in C['e'] if (r[6] or str(r[0]) in G['e']) and r[0] not in OT and r[0] not in I_]
    for r in m:(avis if r[0] in ok_[t] else err)(f'espèce d’ici inconnue de l’outil photo ({t})',nom(r))
# 8. Comparaison en direct
if '--direct' in sys.argv:
    N=int(sys.argv[sys.argv.index('--direct')+1]);S2=json.load(open('/home/claude/travail/compte/sur.json'));random.seed()
    L=[r for r in C['e'] if r[5]>50 and S2.get(str(r[0])) and len(r)<14];ok=0
    for r in random.sample(L,N):
        x=json.loads(subprocess.run(['curl','-s','-m','60','--retry','4','https://api.gbif.org/v1/occurrence/search?'+q.urlencode(dict(taxonKey=S2[str(r[0])],country='FR',hasGeospatialIssue='false',occurrenceStatus='PRESENT',year='2010,2027',limit=0,facet='month',facetLimit=12))],capture_output=True).stdout)
        t=sum(1<<int(c['name'])-1 for c in x['facets'][0]['counts'])
        if abs(x['count']-r[5])>max(5,.03*r[5]):err('en direct : total différent',(nom(r),x['count'],r[5]))
        elif any(c['count']>3 and not (r[8]|r[8]>>12)>>int(c['name'])-1&1 for c in x['facets'][0]['counts']):err('en direct : mois différents',(nom(r),bin(t),bin(r[8])))
        else:ok+=1
    print(f'En direct : {ok} espèces sur {N} identiques')
print(f"{len(C['e'])} espèces de France, {len(M['e'])} du monde, {ns} sons dont {len(VX)} écoutés. Photos par espèce : "+', '.join(f"{k if k<10 else '10 et plus'} : {ph[k]}" for k in sorted(ph)))
for t,l in ERR.items():print('ERREUR',t,len(l),l[:6])
for t,l in AVIS.items():print('avis  ',t,len(l),l[:5])
print('PRÊT' if not ERR else 'PAS PRÊT');sys.exit(bool(ERR))
