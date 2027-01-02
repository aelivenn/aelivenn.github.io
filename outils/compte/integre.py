# Ajoute au catalogue les espèces notées ici que l'appli n'avait pas
import json,re
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));M={r[0] for r in json.load(open(A+'monde.json'))['e']};X=json.load(open('ajoute.json'));R=json.load(open('anc.json'));E=json.load(open(A+'eau.json'));F=json.load(open('m-fr.json'));D=json.load(open('m-64.json'));SE=json.load(open('seuls.json'));S=json.load(open('sur.json'));CX=json.load(open(A+'cles-gbif.json'));AU=json.load(open('autres.json'));K=json.load(open('cles.json'));NJ=json.load(open(A+'noms.json'))
ids={r[0] for r in C['e']};rg={'phylum':'p','class':'c','order':'o','family':'f'};OTE=set();n=0;poi={}
EAUX={'Phoxinus phoxinus':'dr','Parachondrostoma toxostoma':'dr','Leuciscus burdigalensis':'dr','Leuciscus leuciscus':'dr','Petromyzon marinus':'mdr','Cottus gobio':'dr','Gambusia affinis':'de','Gasterosteus aculeatus':'mdre','Gasterosteus gymnurus':'dre','Micropterus salmoides':'dre','Rhodeus amarus':'dre','Lampetra fluviatilis':'mdr','Platichthys flesus':'mdr','Scyliorhinus canicula':'m'}
for k,(c,l,i,nom,fr,ic,anc,obs,ph) in X.items():
    if not i or i in M or l=='Equus caballus':continue
    if l=='Capros aper':fr='Poisson-sanglier'
    if i in ids:
        if l not in('Salpingus planirostris','Planuncus vinzi','Arvicola scherman') and int(k) not in AU.get(str(i),[]):AU.setdefault(str(i),[]).append(int(k))
        continue
    g=ic if ic in C['g'] else 'Animalia';a=[]
    for z in anc:
        r=R.get(str(z))
        if r and r[0] in rg:a.append(z);C['a'].setdefault(str(z),[rg[r[0]],r[1],r[2]])
    m=re.search(r'photos/(\d+)/\w+\.(\w+)',ph[1] or '');cov=0
    if m and ph[3] in C['k'] and 'open-data' in ph[1]:
        au=re.search(r'^\(c\)\s*(.+?),\s',ph[2] or '');cov=[int(m[1]),m[2],(au[1] if au else (ph[2] or '').split(',')[0].replace('no rights reserved','').strip() or 'auteur non précisé')[:60],C['k'].index(ph[3])]
    f=F.get(k) or [0]*13;C['e'].append([i,nom,(fr[:1].upper()+fr[1:]) if fr else 0,C['g'].index(g),a,f[0],c,0,0,cov]);ids.add(i);n+=1
    S[str(i)]=int(k);K[str(i)]=[int(k),'EXACT',l];
    if l!=nom:NJ[str(i)]=l;CX[str(i)]=int(k)
    if g=='Actinopterygii' or l in EAUX:E['f'][str(i)]=EAUX.get(l,'m');E['n'][str(i)]=[(SE.get(k) or D[k])[0],f[0]];poi[l]=[c,f[0]]
json.dump(C,open(A+'catalogue.json','w'),ensure_ascii=False,separators=(',',':'))
for f,d in((A+'eau.json',E),('sur.json',S),(A+'cles-gbif.json',CX),('autres.json',AU),('cles.json',K),(A+'noms.json',NJ)):json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('ajoutées',n,'poissons',poi)
