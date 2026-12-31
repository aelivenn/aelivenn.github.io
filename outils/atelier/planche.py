"""Planches des photos à regarder : python3 plus/planche.py debut n [aleatoire]"""
import json,sys,io,requests
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor as T
a,n=int(sys.argv[1]),int(sys.argv[2]);L=[json.loads(l) for l in open('/home/claude/travail/plus/portraits.jsonl') if l.endswith('\n')];mode=sys.argv[3] if len(sys.argv)>3 else 'r'
deja=set(json.load(open('/home/claude/travail/plus/regardes.json'))) if mode!='tout' else set()
GP={'poisson':('Actinopterygii',),'mer':('Animalia','Mollusca'),'arach':('Arachnida',),'rept':('Reptilia','Amphibia'),'ois':('Aves','Mammalia'),'ins':('Insecta',)}
if mode in GP:
    TX={}
    for l in open('/home/claude/travail/plus/taxa.jsonl'):t=json.loads(l);TX[t['i']]=t['g']
    L=[x for x in L if x['i'] not in deja and TX[x['i']] in GP[mode]];L.sort(key=lambda x:-x['r'])
elif mode=='r':L=[x for x in L if x['i'] not in deja and x['r']>=0];L.sort(key=lambda x:-x['r'])
else:
    import random;L=[x for x in L if (x['r']<0 if mode=='flore' else x['i'] not in deja and x['r']>=0)];random.Random(a).shuffle(L);a=0
L=L[a:a+n];c=14;t=100
S=requests.Session()
def g(x):
    try:
        im=Image.open(io.BytesIO(S.get(f"https://inaturalist-open-data.s3.amazonaws.com/photos/{x['p'][0]}/small.{x['p'][1]}",timeout=30).content)).convert('RGB');w,h=im.size;m=min(w,h);return im.crop(((w-m)//2,(h-m)//2,(w+m)//2,(h+m)//2)).resize((t,t))
    except Exception:return Image.new('RGB',(t,t),'red')
with T(12) as e:I=list(e.map(g,L))
P=Image.new('RGB',(c*(t+2),((len(I)-1)//c+1)*(t+2)),'black');d=ImageDraw.Draw(P)
for k,im in enumerate(I):x,y=k%c*(t+2),k//c*(t+2);P.paste(im,(x,y));d.rectangle((x,y,x+22,y+11),fill='black');d.text((x+1,y),str(k),fill='yellow')
P.save('/home/claude/travail/plus/pl.png');json.dump([x['i'] for x in L],open('/home/claude/travail/plus/pl.json','w'));print(len(L),L[0]['r'],L[-1]['r'])
