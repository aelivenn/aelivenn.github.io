# donnees/abris.json. o : oiseaux codés (sites|formes|attache|bâtisseur|colonie). a : phrases. s : sources.
import csv,json,re,sys,collections
sys.path.insert(0,'/home/claude/travail/abri');sys.path.insert(0,'/home/claude/aelivenn.github.io/outils');sys.setrecursionlimit(10**6)
from cure import R;from rda import ouvrir
D='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(D+'catalogue.json'));M=json.load(open(D+'monde.json'))
L=list(csv.DictReader(open('/home/claude/travail/abri/nests.csv',encoding='utf-8-sig',errors='replace')));N={r['Scientific_name']:r for r in L}
ST=dict(ground='g',tree='t',nontree='b',cliff_bank='c',underground='u',waterbody='w',termite_ant='m');SR=dict(scrape='s',platform='p',cup='c',dome='d',dome_tunnel='t',primary_cavity='1',second_cavity='2');AT=dict(pensile='p',lateral='l',forked='f')
ep=collections.defaultdict(list);rac=lambda e:re.sub(r'(us|a|um|is|e|i|os|on)$','',e)
for r in L:ep[r['Family'],rac(r['Scientific_name'].split()[1])].append(r)
eb={};d=next(iter(ouvrir('/home/claude/travail/td/data/eubirds.rda').values()))
for i,n in enumerate(d['scientificNameStd']):eb[n]=(d['Nest.building'][i],d['Association.during.nesting'][i])
anc={**C['a'],**M['a']}
SY={'Saxicola rubicola':'Saxicola torquatus','Psittacula krameri':'Alexandrinus krameri','Psittacula eupatria':'Palaeornis eupatria','Cecropis rufula':'Cecropis daurica','Curruca cantillans':'Sylvia cantillans','Curruca iberiae':'Sylvia cantillans','Corvus cornix':'Corvus corone','Curruca conspicillata':'Sylvia conspicillata'}
def code(r):
    f=next((anc[str(a)][1] for a in r[4] if str(a) in anc and anc[str(a)][0]=='f'),None);x=N.get(SY.get(r[1],r[1]))
    if not x:
        z=ep.get((f,rac(r[1].split()[1])),[])
        if f=='Laridae' or not z:z=z
        x=z[0] if len(z)==1 else None
    if not x:return None
    if x['Parasite']=='1':return 'P'
    si=''.join(c for k,c in ST.items() if x['NestSite_'+k]=='1');sr=''.join(c for k,c in SR.items() if x['NestStr_'+k]=='1');at='' if x['NestAtt_pensile']!='1' else 'p' if sum(x['NestAtt_'+k]=='1' for k in('basal','forked','lateral'))==0 else 'q'
    if not si and not sr:return None
    e=eb.get(r[1]) or eb.get(x['Scientific_name']) or ('','');b=e[0] if e[0] in('F','B') else '';a={'C':'c','S':'s'}.get(e[1],'x' if e[1] else '')
    return '|'.join([si,sr,at,b,a]).rstrip('|')
O={};manq=[]
for r in C['e']:
    if C['g'][r[3]]=='Aves':
        c=code(r)
        if c:O[r[0]]=c
        else:manq.append(r[2] or r[1])
n0=len(O)
for r in M['e']:
    if C['g'][r[3]]=='Aves' and r[0] not in O:
        c=code(r)
        if c:O[r[0]]=c
S=[];A={}
for i,(t,a,b,s) in R.items():
    if s=='w':k=-1
    else:
        if s not in S:S.append(s)
        k=S.index(s)
    A[i]=[t,a,b,k]
from groupes_abri import GA
F={}
for a,(t,x,b,s) in GA.items():
    if s not in S:S.append(s)
    F[a]=[t,x,b,S.index(s)]
json.dump({'o':O,'a':A,'f':F,'s':S},open(D+'abris.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print('oiseaux France',n0,'monde',len(O)-n0,'manque',manq,os.path.getsize(D+'abris.json')//1000,'ko')
T=collections.Counter(v.split('|')[1] if '|' in v else v for v in O.values());print(T.most_common(40))
