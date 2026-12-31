# Milieu de vie (mer, eau douce, terre) selon les listes de référence réunies par GBIF : WoRMS, FishBase, registres nationaux.
import json,urllib.request,urllib.parse,concurrent.futures as cf,re,time
import os;os.chdir('/home/claude/aelivenn.github.io');A='donnees/';C=json.load(open(A+'catalogue.json'));W=json.load(open(A+'monde.json'));AA={**W['a'],**C['a']}
def j(u):
    for k in range(4):
        try:return json.load(urllib.request.urlopen(u,timeout=40))
        except Exception as e:time.sleep(2**k)
    return {}
EAU={'Odonata','Trichoptera','Plecoptera','Ephemeroptera','Megaloptera'};FAM={'Dytiscidae','Gyrinidae','Haliplidae','Hydrophilidae','Elmidae','Noteridae','Hygrobiidae','Hydraenidae','Dryopidae','Scirtidae','Helophoridae','Hydrochidae','Gerridae','Notonectidae','Corixidae','Nepidae','Naucoridae','Veliidae','Hydrometridae','Pleidae','Mesoveliidae','Aphelocheiridae','Belostomatidae','Saldidae','Culicidae','Simuliidae','Chironomidae','Chaoboridae','Dixidae','Osmylidae','Sisyridae','Athericidae','Blephariceridae','Crambidae','Donaciidae','Ephydridae','Coelopidae','Machilidae','Limoniidae'}
P=[]
for r in C['e']+W['e']:
    g=C['g'][r[3]];n={AA.get(str(a),['','',''])[1] for a in r[4]}
    if g=='Actinopterygii' or g=='Insecta' and (n&EAU or n&FAM):P.append((r[0],r[1],g,sorted(n&(EAU|FAM))))
print(len(P))
def un(p):
    m=j('https://api.gbif.org/v1/species/match?'+urllib.parse.urlencode({'name':{'Micropterus nigricans':'Micropterus salmoides'}.get(p[1],p[1]),'kingdom':'Animalia','strict':'true'}));k=m.get('speciesKey') or m.get('usageKey')
    if not k:return p[0],None
    d=j(f'https://api.gbif.org/v1/species/{k}/speciesProfiles?limit=100').get('results',[]);s={'m':0,'d':0,'s':0,'t':0,'M':0};src=set()
    for x in d:
        h=(x.get('habitat') or '').lower();v={'m':x.get('marine') or 'marine' in re.split(r'[|,; ]+',h),'d':x.get('freshwater') or 'freshwater' in h,'s':'brackish' in h,'t':x.get('terrestrial') or 'terrestrial' in h}
        s['M']+=x.get('marine') is True
        for q in v:
            if v[q]:s[q]+=1;src.add(x.get('source'))
    return p[0],[s,sorted(filter(None,src))[:3]]
with cf.ThreadPoolExecutor(6) as ex:R=dict(ex.map(un,P))

import glob
T={}
ids={str(p[0]) for p in P}
for f in glob.glob('donnees/textes/*.json'):
    x=json.load(open(f))
    for i in ids&set(x):T[i]=x[i]
RIV=re.compile(r"\b(rivi[èe]res?|ruisseau[x]?|torrents?|fleuves?|cours d['’]eau|eaux? (?:vives?|courantes?)|courants? rapides?)\b",re.I);ETG=re.compile(r"\b([ée]tangs?|lacs?|mares?|marais|eaux? (?:stagnantes?|calmes?|dormantes?)|tourbi[èe]res?)\b",re.I)
RESTE=set('Nepidae Notonectidae Corixidae Naucoridae Pleidae Aphelocheiridae Belostomatidae'.split());TERRE=set('Dytiscidae Gyrinidae Haliplidae Hydrophilidae Elmidae Noteridae Hygrobiidae Hydraenidae Helophoridae Hydrochidae'.split());AIR=EAU|set('Sisyridae Athericidae Culicidae Simuliidae Chironomidae Chaoboridae Dixidae'.split());SUR=set('Gerridae Veliidae Hydrometridae Mesoveliidae'.split())
ici=dict(json.load(open('/home/claude/travail/ici.json')));O={'f':{},'i':{},'n':{str(k):v for k,v in ici.items()}}
sans=0
for i,la,g,k in P:
    k=set(k);v=(R.get(i) or [{'m':0,'d':0,'s':0,'t':0}])[0];t=T.get(str(i));x='' if not t or t.get('g') else ' '.join([t.get('intro') or '',(t.get('p') or {}).get('habitat','')]);r=('r' if RIV.search(x) else '')+('e' if ETG.search(x) else '')
    if g=='Actinopterygii':
        c=('m' if v['m'] and (v.get('M') or v['m']>=.4*v['d']) else '')+('d' if v['d'] else '')
        if not c:sans+=1
        O['f'][i]=c+(r if 'd' in c else '')
    else:
        if v['m'] and (not v['d'] and k&{'Machilidae','Coelopidae','Chironomidae'} or la.startswith('Aepophilus')):w='m'
        elif k&RESTE:w='E'
        elif k&SUR:w='S'
        elif k&TERRE and not(v['t'] and not v['d']):w='T'
        elif k&AIR:w='A'
        else:continue
        O['i'][i]=w+(r if w!='m' else '')
O['c']=json.load(open('donnees/eau.json'))['c'];json.dump(O,open('donnees/eau.json','w'),separators=(',',':'));import collections
print('sans milieu',sans,collections.Counter(O['f'].values()),collections.Counter(O['i'].values()))
N={r[0]:(r[2] or r[1]) for r in C['e']+W['e']};print([N[i] for i,w in O['i'].items() if w=='m'],[N[i] for i in ici if not O['f'].get(i)],{N[i]:O['f'][i] for i in list(ici)[:40]})
