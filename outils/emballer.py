"""Assemble le catalogue compact lu par l'appli."""
import json,re,os
C='/home/claude/travail/cat/'
fr=json.load(open(C+'france.json')); pb=json.load(open(C+'pyrenees-atlantiques.json')); A=json.load(open(C+'ancetres.json'))
M64=json.load(open(C+'mois-64.json')); MF=json.load(open(C+'mois-fr.json')) if os.path.exists(C+'mois-fr.json') else {}
G=['Aves','Mammalia','Reptilia','Amphibia','Actinopterygii','Mollusca','Arachnida','Insecta','Plantae','Fungi','Chromista','Protozoa','Animalia']
K=['cc0','cc-by','cc-by-sa','cc-by-nc','cc-by-nc-sa']
masque=lambda m:sum(1<<i for i,x in enumerate(m) if x) if m else 0
PL=json.load(open(C+'photos-libres.json')) if os.path.exists(C+'photos-libres.json') else {}
VUES=set(json.load(open('outils/photos-libres-vues.json')))  # animaux : seulement les photos regardées une par une
retir=set(json.load(open('donnees/photos-retirees.json'))) if os.path.exists('donnees/photos-retirees.json') else set()
# Ce qui vit sous l'eau est mis de côté (demande du 30/12/2026). Mettre MER=True pour le remettre.
MER=False
def terrestre(t):
    n={A[str(a)][1] for a in t['a'][:-1] if str(a) in A}; g=t['g']
    if g in('Aves','Mammalia','Reptilia','Amphibia','Insecta','Fungi'): return True
    if g in('Actinopterygii','Chromista'): return False
    if g=='Arachnida': return 'Pycnogonida' not in n
    if g=='Protozoa': return 'Mycetozoa' in n
    if g=='Plantae': return not n&{'Rhodophyta','Ulvophyceae','Posidoniaceae','Zosteraceae','Cymodoceaceae','Charophyceae','Zygnematophyceae','Chlorophyceae','Trebouxiophyceae'}
    if g=='Mollusca': return bool(n&{'Stylommatophora','Pomatiidae','Cochlostomatidae','Aciculidae','Carychiidae'}) or t['l'].startswith('Carychium')
    return bool(n&{'Oniscidea','Diplopoda','Chilopoda','Entognatha','Collembola','Crassiclitellata','Lumbricidae','Geoplanidae','Astacidae','Cambaridae'})
L=[];anc={}
for i in {**fr,**pb}:
    t=fr.get(i) or pb[i]
    if t['r']!='species' or not (MER or terrestre(t)): continue
    ch=[];
    for a in t['a'][:-1]:
        x=A.get(str(a))
        if x and x[0] in('phylum','class','order','family'): ch.append(a); anc[a]=[x[0][0],x[1],x[2]]
    p=t['p']; ph=0
    if i in PL and (t['g'] in('Plantae','Fungi','Protozoa') or i in VUES): p=PL[i]
    if p[0] and p[3] in K and p[0] not in retir and 'inaturalist-open-data' in (p[1] or ''):
        e=p[1].rsplit('.',1)[-1]; au=re.sub(r'^\(c\)\s*','',(p[2] or ''));au=re.split(r', some rights| \(CC|, no rights|, uploaded',au)[0].strip() or 'auteur non précisé'
        if au.startswith('no rights'): au='domaine public'
        ph=[p[0],e,au,K.index(p[3])]
    L.append([int(i),t['l'],t['f'] or 0,G.index(t['g']),ch,fr.get(i,{}).get('n',0),pb.get(i,{}).get('n',0),masque(M64.get(i)),masque(MF.get(i)),ph])
# Portraits contrôlés à l'œil, prioritaires.
PV=json.load(open('outils/portraits-verifies.json')) if os.path.exists('outils/portraits-verifies.json') else {}
for r in L:
    if str(r[0]) in PV: r[9]=PV[str(r[0])]
L.sort(key=lambda r:-r[5])
json.dump({'maj':'2026-12-30','g':G,'k':K,'a':anc,'e':L},open('donnees/catalogue.json','w'),ensure_ascii=False,separators=(',',':'))
import collections;print(collections.Counter(G[r[3]] for r in L));print(len(L),os.path.getsize('donnees/catalogue.json')/1e6,'Mo', sum(1 for r in L if r[9]))
