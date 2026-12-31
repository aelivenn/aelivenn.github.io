# Décide quels sons restent. Strict : voix humaine, machine, son étouffé, animal absent ou noyé dans le bruit.
import json,collections
C=json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'));I={r[0]:(r[2] or r[1],C['g'][r[3]]) for r in C['e']}
CONF={'eider','guifette','bernache','oie','cygne','canard','grèbe','corbeau','corneille','grand labbe','goéland','mouette','sterne'}
def juge(x):
    if 'ko' in x:return 'illisible'
    nom,g=I.get(x['t'],('?','?'));e=x['esp'];b=x['bn'];d=max(x['d'],1);sur=e is not None and e>=.8
    v=x['voix'][0];hv=b.get('Human vocal',0)
    if g in('Reptilia','Arachnida','Fungi','Plantae'):return 'espèce sans voix'
    if hv>.45 or v>.8 and x['vad'][0]>.35 or x['vad'][0]>1.2 and v>.4 and not sur or v>.92 and x['voix'][2]>1 or b.get('Human whistle',0)>.6 or b.get('Human non-vocal',0)>.6 and not sur:return 'voix humaine'
    if b.get('Dog',0)>.7 or b.get('Gun',0)>.5 or b.get('Siren',0)>.5 or b.get('Power tools',0)>.5 or b.get('Fireworks',0)>.6:return 'autre bruit'
    m,q,n=x['machine'];frac=min(1,n*.48/d)
    if q in('Printer','Camera','Single-lens reflex camera','Typing','Computer keyboard','Music','Radio','Television','Telephone','Sewing machine','Clicking','Static','Beep, bleep','Tools','Drill','Power tool','Chainsaw','Lawn mower','Vacuum cleaner') and m>.45 and not(sur and m<.7):return 'machine'
    if b.get('Engine',0)>.5 or frac>.35 and m>.5 and x['snr']<30 or frac>.6 and m>.6:return 'moteur ou grondement'
    if x['coupe']<4300 and g in('Aves','Insecta') and (e is None or e<.9):return 'étouffé'
    if x['snr']<(17 if sur else 20):return 'trop de bruit de fond'
    if g=='Aves' and e is not None and e<.35:return 'animal pas reconnu'
    if x['sat']>.02:return 'saturé'
    return None
def note(x):
    e=x['esp'] if x['esp'] is not None else .6;d=max(x['d'],1);return e*2+min(x['snr'],45)/20-x['voix'][0]-.6*x['machine'][0]*min(1,x['machine'][2]*.48/d)-.4*x['vent'][0]+min(x['coupe'],14000)/14000*.6
if __name__=='__main__':
    L=[json.loads(l) for l in open('cris/audit.jsonl')];R=collections.Counter(juge(x) or 'BON' for x in L);print(R);n=collections.Counter();t=collections.Counter()
    for x in L:t[x['t']]+=1;n[x['t']]+=juge(x) is None
    print('espèces',len(t),'sans son',sum(n[i]==0 for i in t),'moins de 4',sum(n[i]<4 for i in t))
    print([I.get(i,('?',))[0] for i in t if n[i]==0][:80]);g=collections.Counter((I.get(x['t'],('?','?'))[1],juge(x) or 'BON') for x in L);print({k:v for k,v in g.items() if k[0]!='Aves'})
