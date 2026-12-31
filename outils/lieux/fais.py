"""Fabrique donnees/lieux.json et milieux : une photo du lieu de vie par espèce, sinon celle d'une espèce proche, et les paysages."""
import json,re,os,io,collections,subprocess,requests
from PIL import Image
R='/home/claude/aelivenn.github.io/';W='/home/claude/travail/lieu/';D=R+'donnees/'
C=json.load(open(D+'catalogue.json'));M=json.load(open(D+'monde.json'));K=C['k'];A=json.load(open(D+'abris.json'));ret=set(json.load(open(D+'photos-retirees.json')))
def au(t):
    a=re.split(r', some rights| \(CC|, no rights|, uploaded',re.sub(r'^\(c\)\s*','',t))[0].strip();return 'domaine public' if a.startswith('no rights') else a
KT={'nid':'n','terrier':'t','toile':'w','abri':'a','cocon':'c','galle':'g','mine':'m'};PR='ntwacgm'
ES={r[0]:(r[1],C['g'][r[3]],r[4]) for r in C['e']}
for r in M['e']:ES[r[0]]=(r[1],C['g'][r[3]],r[4] if isinstance(r[4],list) else [])
p={}
for i,c,x in sorted((x for x in json.load(open(R+'outils/traces-choix.json')) if x[1] in KT),key=lambda x:PR.index(KT[x[1]])):
    if x[3] in K and i not in p and x[0] not in ret:p[i]=[KT[c],x[0],x[1],au(x[2]),K.index(x[3])]
for i,x in json.load(open(W+'choix.json')).items():p[int(i)]=[x[0],x[1],x[2],au(x[3]),K.index(x[4])]
B=json.load(open(W+'bat.json'))
for k in (9,21,39,52,68):p[B[k][5]]=['i',B[k][0],B[k][1],au(B[k][2]),K.index(B[k][3])]
for i in json.load(open(W+'non.json')) if os.path.exists(W+'non.json') else []:p.pop(i,None)
# La même photo va aussi dans « Ses indices » : outils/traces-choix.json, en tête de l'espèce
TC=json.load(open(R+'outils/traces-choix.json'));deja={x[2][0] for x in TC};neuf=[]
src={int(i):x[1:] for i,x in json.load(open(W+'choix.json')).items()};src.update({B[k][5]:B[k][:5] for k in (9,21,39,52,68)})
for i,x in src.items():
    if i not in p or x[0] in deja or i not in ES:continue
    q=p[i][0];ins=ES[i][1] not in('Aves','Mammalia','Reptilia','Amphibia');c={'n':'abri' if ins else 'nid','t':'terrier','j':'terrier','h':'terrier','k':'terrier','i':'terrier','a':'abri' if ins else 'terrier','c':'cocon','y':'cocon','z':'abri','f':'abri','e':'abri','v':'abri','b':'cocon','w':'toile','o':'oeuf','p':'oeuf','l':0}.get(q)
    if c:neuf.append([i,c,x[:5]])
json.dump(neuf+TC,open(R+'outils/traces-choix.json','w'),ensure_ascii=False,separators=(',',':'));print('indices en plus',len(neuf))
# exemples posés à la main : mammifères, reptiles et amphibiens sans photo à eux
T={};x={}
def ex(k,src,nom):T[k]=[*p[src],nom]
ex('champs',44280,'terrier de Campagnol des champs');ex('berge',45748,'terrier de Campagnol amphibie, dans une berge');ex('blaireau',855297,'terrier de Blaireau européen');ex('pic',17835,'trou d’arbre creusé par un pic');ex('grotte',40645,'des Grands rhinolophes suspendus à la roche');ex('toit',40281,'des Murins à oreilles échancrées entre deux poutres');ex('fente',40509,'une sérotine dans une fente de rocher');ex('renard',42069,'terrier de Renard roux');ex('souche',43042,'abri de feuilles mortes d’un Hérisson')
for l,k,ph in ((( 41812,),'champs','Il se cache aussi dans un terrier, une souche ou un tas de bois.'),((922459,),'blaireau','Il s’y installe, comme dans un trou d’arbre ou un tas de bois.'),((46859,47041),'berge','Il vit au bord de l’eau, dans ce genre de trou.'),((45459,1431618,46640),'champs','Le même genre de galerie, chez un petit rongeur.'),((424254,74908,40391,40573,74697,40581),'pic','Beaucoup de chauves-souris s’abritent dans ce genre de trou.'),((40415,1596127,40383),'toit','Le même genre de gîte, chez une autre chauve-souris.'),((765528,),'fente','Le même genre de gîte, chez une autre chauve-souris.'),((30929,26904,65450,27726),'champs','Il peut s’abriter dans ce genre de trou.')):
    for i in l:
        if i not in p:x[i]=[k,ph]
# espèces proches
par=collections.defaultdict(list);fam=collections.defaultdict(list)
for i in p:
    if i in ES:
        n,g,l=ES[i];par[n.split(' ')[0]].append(i)
        if l:fam[l[-1]].append(i)
O=A['o'];f1=lambda i:(O.get(str(i),'|').split('|')+['',''])[:2]
e={}
for i,(n,g,l) in ES.items():
    if i in p or i in x:continue
    G=[j for j in par.get(n.split(' ')[0],[]) if j!=i and p[j][0] not in 'py'];F=[j for j in fam.get(l[-1],[]) if p[j][0] not in 'py'] if l else []
    if g=='Aves':
        s,f=f1(i)
        if not f or O.get(str(i))=='P':continue
        ok=lambda j:(lambda a:a[1] and a[1][0]==f[0] and set(a[0])&set(s))(f1(j));q=[(j,1) for j in G if ok(j)] or [(j,2) for j in F if ok(j)]
    elif g=='Mammalia':q=[(j,1) for j in G if p[j][0]!='i']
    elif g in('Arachnida','Insecta'):
        sorte=next((A['f'][str(a)][0] for a in reversed(l) if str(a) in A['f']),'');q=[(j,1) for j in G if p[j][0] in 'wngmctufar']
        if not q and sorte=='toile':q=[(j,2) for j in F if p[j][0]=='w']
        if not q and 47336 in l:q=[(j,2) for j in F if p[j][0] in 'art']
    else:q=[(j,1) for j in G if p[j][0]=='t']
    if q:
        fr={r[0] for r in C['e'] if r[6]} if not e else fr;q.sort(key=lambda z:(z[0] not in fr,));e[i]=list(q[0])
# paysages choisis à l'œil
m={};os.makedirs(R+'milieux',exist_ok=True);X=json.load(open(W+'mi-choix.json')) if os.path.exists(W+'mi-choix.json') else {}
for k,q in X.items():
    o=R+f'milieux/{k}.webp'
    if not os.path.exists(o):
        im=Image.open(R+'paysages/'+q[1] if q[0]=='pay' else io.BytesIO(requests.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{q[0]}/large.{q[1]}',timeout=60).content)).convert('RGB');w,h=im.size;r=186/132
        if w/h>r:im=im.crop(((w-int(h*r))//2,0,(w+int(h*r))//2,h))
        else:t=max(0,int((h-w/r)*.45));im=im.crop((0,t,w,t+int(w/r)))
        im.resize((558,396),Image.LANCZOS).save(o,quality=78)
    m[k]=[au(q[2]),K.index(q[3])]
g=json.load(open(W+'genre.json')) if os.path.exists(W+'genre.json') else {}
json.dump({'p':p,'e':e,'x':x,'t':T,'g':g,'m':m},open(D+'lieux.json','w'),ensure_ascii=False,separators=(',',':'))
loc=[r for r in C['e'] if r[6]];c=collections.Counter()
for r in loc:c[(C['g'][r[3]],'sienne' if r[0] in p else 'proche' if r[0] in e or r[0] in x else '-')]+=1
print(len(p),len(e),len(x),len(m),os.path.getsize(D+'lieux.json')//1024,'Ko');print(dict(c))
