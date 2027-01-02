# Galeries gardées dans l'appli (9 photos libres au plus) ; donne aussi une photo de profil aux espèces qui n'en avaient pas
import json,os,collections
A='/home/claude/aelivenn.github.io/donnees/';T='/home/claude/travail/';C=json.load(open(A+'catalogue.json'));M=json.load(open(A+'monde.json'));G=json.load(open(T+'compte/gal.json'));N={}
for l in open(T+'clip/mort.jsonl'):
    x=json.loads(l);N[x[0]]=x
CHOIX=json.load(open(A+'../outils/galeries-choisies.json'));PL=json.load(open(T+'compte/plus.json'));K=C['k'];L=[{} for _ in range(128)];n=collections.Counter();R=set(json.load(open(A+'photos-retirees.json')));ICI=set(json.load(open(T+'ici.json')))
for r in C['e']:
    o=[];bete=C['g'][r[3]] not in('Plantae','Fungi','Chromista','Protozoa')
    i=str(r[0])
    for p in CHOIX.get(i) or G.get(i,[])+PL.get(i,[]):
        if p[0] in R or p[3] not in K or min(p[4],p[5])<500 and p[4]:continue
        if p[0] in {x[0] for x in o} or sum(x[2]==p[2][:60] for x in o)>2:continue
        if i not in CHOIX and bete and (p[0] not in N or N[p[0]][1]>.3):n['écartée' if p[0] in N else 'pas vue']+=1;continue
        o.append([p[0],p[1],p[2][:60],K.index(p[3])])
        if len(o)>=9:break
    if i in CHOIX:r[9]=o[0]
    if o and not r[9]:r[9]=o[0];n['nouveau profil'+(' ici' if r[0] in ICI else '')]+=1
    if o:L[r[0]%128][r[0]]=o;n['espèces']+=1;n['photos']+=len(o)
    if r[0] in ICI:n['ici avec %s photos'%('3 et plus' if len({x[0] for x in o}|({r[9][0]} if r[9] else set()))>=3 else '0 à 2')]+=1
os.makedirs(A+'galeries',exist_ok=True)
for i,d in enumerate(L):json.dump(d,open(A+f'galeries/{i}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(C,open(A+'catalogue.json','w'),ensure_ascii=False,separators=(',',':'));print(dict(n))
