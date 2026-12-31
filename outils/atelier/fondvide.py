# Y a-t-il un animal dans ce carré ? Petite balance de 512 poids, apprise sur des photos d'animaux et des paysages vides, plantes et champignons.
import sys,json,glob,io,random,urllib.request,time,concurrent.futures as cf,numpy as np;sys.path.insert(0,'verif');import os
from PIL import Image
D=os.getcwd();os.chdir('verif');import oeil;os.chdir(D)
A='/home/claude/aelivenn.github.io/';random.seed(3)
def emb(i):
    x=oeil.S.run(None,{oeil.nom:(((np.asarray(i.convert('RGB').resize((224,224),Image.BICUBIC),'f4')/255-oeil.MO)/oeil.EC).transpose(2,0,1))[None].astype('f4')})[0].reshape(-1);return x/np.linalg.norm(x)
X=[];Y=[];Gp=[]
pay=[p for p in json.load(open(A+'donnees/paysages.json')) if not p.get('a')];print(len(pay))
for n,p in enumerate(pay):
    i=Image.open(A+'paysages/'+p['f']).convert('RGB')
    for _ in range(6):
        s=int(min(i.size)*random.choice([1,.7,.45,.3]));x=random.randint(0,i.width-s);y=random.randint(0,i.height-s);X.append(emb(i.crop((x,y,x+s,y+s))));Y.append(0);Gp.append(('p',n))
C=json.load(open(A+'donnees/catalogue.json'));E={r[0]:r for r in C['e']};G=C['g']
loc=json.load(open(A+'donnees/groupes.json'))['e'];F=[r for r in C['e'] if str(r[0]) in loc and r[9]];fa=[r for r in F if G[r[3]] in('Aves','Mammalia','Reptilia','Amphibia')];ins=[r for r in F if G[r[3]] in('Insecta','Arachnida')];pl=[r for r in F if G[r[3]] in('Plantae','Fungi')]
L=[(r,1) for r in random.sample(fa,300)+random.sample(ins,170)]+[(r,0) for r in random.sample(pl,330)]
def dl(q):
    try:return Image.open(io.BytesIO(urllib.request.urlopen(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{q[0][9][0]}/medium.{q[0][9][1]}',timeout=30).read())).convert('RGB')
    except Exception:return None
with cf.ThreadPoolExecutor(12) as ex:I=list(ex.map(dl,L))
for n,((r,y),i) in enumerate(zip(L,I)):
    if i is None:continue
    m=min(i.size)
    for s in(m,int(m*.6)):x,z=(i.width-s)//2,(i.height-s)//2;X.append(emb(i.crop((x,z,x+s,z+s))));Y.append(y);Gp.append(('a',n))
X=np.array(X,'f4');Y=np.array(Y,'f4');np.savez('fondvide.npz',X=X,Y=Y,G=np.array([f'{a}{b}' for a,b in Gp]));print(X.shape,Y.mean())
