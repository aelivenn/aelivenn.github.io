"""Chiffres et modes de vie, tirés de bases publiées. Chaque valeur garde le code de sa source.
Bases lues dans la collection traitdata (RS-eco), noms d'origine conservés."""
import sys,json,re; sys.path.insert(0,'outils'); sys.setrecursionlimit(10**6)
from rda import ouvrir
C='/home/claude/travail/cat/'; T='/home/claude/travail/td/data/'
noms={t['l'] for n in('france','pyrenees-atlantiques') for t in json.load(open(C+n+'.json')).values()}|{x.strip() for x in open('outils/echantillon.txt')}
# Noms récents : les bases publiées gardent souvent l'ancien (Troglodytes troglodytes pour Nannus troglodytes). Jamais un nom qui est celui d'une autre espèce de l'appli.
_C=json.load(open('donnees/catalogue.json'));_N=json.load(open('donnees/noms.json'));_K=json.load(open('/home/claude/travail/compte/cles.json'));_T={r[1] for r in _C['e']};noms|=_T;ALIAS={}
for r in _C['e']:
    for o in [*_N.get(str(r[0]),'').split('|'),(_K.get(str(r[0])) or [0,0,''])[2] or '']:
        if len(o.split())==2 and o[:1].isupper() and o.split()[1].islower() and o not in _T:ALIAS.setdefault(o,r[1])
def base(f):
    d=next(iter(ouvrir(T+f+'.rda').values())); S=d['scientificNameStd']; A2={};G=d.get('Genus');E=d.get('Species'); o={}
    for i in range(len(S)):
        for n in {S[i],(f"{G[i]} {E[i]}" if G and E else None)}:
            if n in noms and n not in o: o[n]={c:d[c][i] for c in d}
            elif n in ALIAS: A2.setdefault(ALIAS[n],{c:d[c][i] for c in d})
    for n,x in A2.items(): o.setdefault(n,x)
    print(f,len(o),'dont anciens noms',len(A2)); return o
SRC={'eub':['Storchová et Hořák, 2018, traits de vie des oiseaux d’Europe','https://doi.org/10.1111/geb.12709'],
'elt':['EltonTraits 1.0, Wilman et al., 2014','https://doi.org/10.1890/13-1917.1'],'pan':['PanTHERIA, Jones et al., 2009','https://doi.org/10.1890/08-1494.1'],
'age':['AnAge, base de longévité animale','https://genomics.senescence.info/species/'],'amn':['Amniote, Myhrvold et al., 2015','https://doi.org/10.1890/15-0846R.1'],
'amp':['AmphiBIO, Oliveira et al., 2017','https://doi.org/10.1038/sdata.2017.123'],'liz':['Meiri, 2018, traits des lézards','https://doi.org/10.1111/geb.12773'],
'mig':['Eyres et Fritz, 2017, comportement migratoire des oiseaux','https://doi.org/10.12761/SGN.2017.10058'],'poi':['FISHMORPH, Brosse et al., 2021','https://doi.org/10.1111/geb.13395']}
def nb(x,d=1):
    x=float(x); s=f'{x:.0f}' if x>=100 or abs(x-round(x))<.05 else f'{x:.{d}f}'; return s.replace('.',',')
def poids(g):
    g=float(g); return nb(g/1e6)+' t' if g>=1e6 else nb(g/1000)+' kg' if g>=1000 else nb(g)+' g'
def cm(x): x=float(x); return nb(x/100,2)+' m' if x>=100 else nb(x)+' cm'
def ans(y): return nb(y)+(' an' if float(y)<2 else ' ans')
def jours(d): d=float(d); return nb(d/30.44)+' mois' if d>=90 else nb(d)+' jours'
eub,elb,elm,pan,age,amn,amp,liz,mig,poi=[base(x) for x in('eubirds','elton_birds','elton_mammals','pantheria','an_age','amniota','amphibio','lizard_traits','migbehav_birds','fishmorph')]
HAB=dict(zip('Deciduous.forest Coniferous.forest Woodland Shrub Savanna Tundra Grassland Mountain.meadows Reed Swamps Desert Freshwater Marine Rocks Human.settlements'.split(),
 'foret foret bosquet buisson savane toundra prairie montagne roseliere marais desert douce mer rocher ville'.split()))
REG=[('Diet.Inv','invertébrés'),('Diet.Vend','mammifères et oiseaux'),('Diet.Vect','reptiles et amphibiens'),('Diet.Vfish','poissons'),('Diet.Vunk','autres vertébrés'),('Diet.Scav','charogne'),('Diet.Fruit','fruits'),('Diet.Nect','nectar'),('Diet.Seed','graines'),('Diet.PlantO','autres plantes')]
R={}
for n in sorted(noms):
    v=[];tag=set();reg=None
    def a(l,val,s):
        if val is not None and l not in [x[0] for x in v]: v.append([l,val,s])
    b=eub.get(n)
    if b:
        g=b.get
        if g('LengthU_MEAN'): a('Longueur',cm(g('LengthU_MEAN')),'eub')
        if g('WeightM_MEAN') and g('WeightF_MEAN') and g('WeightM_MEAN')!=g('WeightF_MEAN'): a('Poids du mâle',poids(g('WeightM_MEAN')),'eub');a('Poids de la femelle',poids(g('WeightF_MEAN')),'eub')
        elif g('WeightU_MEAN'): a('Poids',poids(g('WeightU_MEAN')),'eub')
        if g('Life.span'): a('Longévité maximale connue',ans(g('Life.span')),'eub')
        if g('Clutch_MIN') and g('Clutch_MAX'): a('Œufs par ponte',f"{nb(g('Clutch_MIN'))} à {nb(g('Clutch_MAX'))}" if g('Clutch_MIN')!=g('Clutch_MAX') else nb(g('Clutch_MIN')),'eub')
        if g('Incubation.period'): a('Couvaison',jours(g('Incubation.period')),'eub')
        if g('Fledging.period'): a('Envol des jeunes',jours(g('Fledging.period')),'eub')
        if g('Age.of.first.breeding'): a('Première reproduction',ans(g('Age.of.first.breeding')),'eub')
        for k,h in HAB.items():
            if g(k)==1: tag.add(h)
        if g('Sedentary')==1: tag.add('sedentaire')
        if g('Long.distance.migrant')==1 or g('Short.distance.migrant')==1: tag.add('migrateur')
        L=[x for k,x in(('Sedentary','sédentaire'),('Facultative.migrant','migrateur selon les années'),('Short.distance.migrant','migrateur sur courte distance'),('Long.distance.migrant','migrateur au long cours')) if g(k)==1]
        if L: a('Déplacements',', '.join(L)+(' (selon les populations)' if len(L)>1 else ''),'eub')
    e=elb.get(n) or elm.get(n)
    if e:
        r=[(e[k],l) for k,l in REG if e.get(k)]; r.sort(reverse=True)
        if r and (e.get('Diet.Certainty') or 'D')[0] in 'ABC': reg=[[l,int(p)] for p,l in r]
        if n in elb and e.get('BodyMass.SpecLevel') in(1,1.0): a('Poids',poids(e['BodyMass.Value']),'elt') if not any(x[0].startswith('Poids') for x in v) else 0
        if n in elb: 
            if e.get('Nocturnal')==1: a('Activité','surtout la nuit','elt');tag.add('nocturne')
            elif e.get('Nocturnal')==0: tag.add('diurne')
        elif (e.get('Activity.Certainty') or 'D')[0] in 'ABC':
            L=[x for k,x in(('Activity.Nocturnal','nuit'),('Activity.Crepuscular','crépuscule'),('Activity.Diurnal','jour')) if e.get(k)==1]
            if L: a('Activité',', '.join(L),'elt')
            if e.get('Activity.Nocturnal')==1: tag.add('nocturne')
            if e.get('Activity.Diurnal')==1: tag.add('diurne')
    p=pan.get(n)
    if p:
        g=p.get
        if g('AdultHeadBodyLen_mm'): a('Longueur, tête et corps',cm(g('AdultHeadBodyLen_mm')/10),'pan')
        if g('AdultBodyMass_g'): a('Poids',poids(g('AdultBodyMass_g')),'pan')
        if g('GestationLen_d'): a('Gestation',jours(g('GestationLen_d')),'pan')
        if g('LitterSize'): a('Petits par portée, en moyenne',nb(g('LitterSize')),'pan')
        if g('WeaningAge_d'): a('Sevrage',jours(g('WeaningAge_d')),'pan')
        if g('HomeRange_km2'): a('Domaine vital',(lambda k:nb(k,1)+' km²' if k>=1 else nb(k*100,1)+' ha' if k*100>=.1 else nb(k*1e6)+' m²')(float(g('HomeRange_km2'))),'pan')
    x=age.get(n)
    if x and x.get('Maximum.longevity..yrs.') and not any('Longévité' in y[0] for y in v): a('Longévité maximale connue',ans(x['Maximum.longevity..yrs.'])+(' (en captivité)' if x.get('Specimen.origin')=='captivity' else ''),'age')
    m=amn.get(n)
    if m:
        if m.get('adult_body_mass_g') and not any(y[0].startswith('Poids') for y in v): a('Poids',poids(m['adult_body_mass_g']),'amn')
        if m.get('maximum_longevity_y') and not any('Longévité' in y[0] for y in v): a('Longévité maximale connue',ans(m['maximum_longevity_y']),'amn')
        if m.get('litter_or_clutch_size_n') and not any(y[0].startswith(('Œufs','Petits')) for y in v): a('Taille moyenne de la ponte ou de la portée',nb(m['litter_or_clutch_size_n']),'amn')
    m=amp.get(n)
    if m:
        g=m.get
        if g('Body_size_mm'): a('Taille maximale',cm(g('Body_size_mm')/10),'amp')
        if g('Body_mass_g'): a('Poids maximal',poids(g('Body_mass_g')),'amp')
        if g('Longevity_max_y'): a('Longévité maximale connue',ans(g('Longevity_max_y')),'amp')
        if g('Litter_size_min_n') and g('Litter_size_max_n'): a('Œufs ou larves par ponte',nb(g('Litter_size_min_n'))+' à '+nb(g('Litter_size_max_n')),'amp')
        L=[y for k,y in(('Noc','nuit'),('Crepu','crépuscule'),('Diu','jour')) if g(k)==1]
        if L: a('Activité',', '.join(L),'amp')
        if g('Noc')==1: tag.add('nocturne')
        if g('Diu')==1: tag.add('diurne')
    m=liz.get(n)
    if m:
        try: a('Longueur sans la queue, maximum',cm(float(m['maximum SVL'])/10),'liz')
        except: pass
        if m.get('smallest clutch') and m.get('largest clutch'): a('Œufs ou petits par ponte',nb(m['smallest clutch'])+' à '+nb(m['largest clutch']),'liz')
        z={'Diurnal':'jour','Nocturnal':'nuit','Cathemeral':'jour et nuit'}.get(m.get('Activity time'))
        if z: a('Activité',z,'liz'); tag.add('diurne' if 'jour' in z else 'nocturne')
        z={'Oviparous':'pond des œufs','Viviparous':'met au monde des petits formés','Mixed':'pond des œufs ou met au monde des petits, selon les populations'}.get(m.get('reproductive mode'))
        if z: a('Reproduction',z,'liz')
    m=mig.get(n)
    if m and not b:
        s=str(m.get('Migratory_status') or '')
        z={'resident':'sédentaire','directional migratory':'migrateur','dispersive migratory':'se disperse après la nidification','nomadic':'nomade'}.get(s)
        if z: a('Déplacements',z,'mig'); tag.add('sedentaire' if z=='sédentaire' else 'migrateur') if z in('sédentaire','migrateur') else 0
    m=poi.get(n)
    if m and m.get('MBl'): a('Longueur maximale',cm(m['MBl']),'poi')
    if v or reg or tag: R[n]=dict(v=v,**({'r':reg} if reg else {}),**({'t':sorted(tag)} if tag else {}))
# Ce que les grandes bases n'ont pas : lu à la main sur des pages citées (outils/mesures-plus.json). Une valeur choisie remplace celle de la base.
_P=json.load(open('outils/mesures-plus.json'));SRC.update(_P['s'])
for n,l in _P['e'].items():
    x=R.setdefault(n,{'v':[]});k={re.split('[ ,]',y[0])[0] for y in l};x['v']=l+[y for y in x['v'] if re.split('[ ,]',y[0])[0] not in k]
json.dump({'s':SRC,'e':R},open('donnees/mesures.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(R)); 
for n in('Strix aluco','Erinaceus europaeus','Salamandra salamandra','Lacerta bilineata','Vipera aspis','Gypaetus barbatus','Tursiops truncatus'): print(n,R.get(n))
