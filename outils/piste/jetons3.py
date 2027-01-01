# python3 jetons3.py n k liste sortie mode : mode 't' = une vue entière tirée au hasard (recul, rotation, léger recadrage, lumière) ; 'e1','e2','c' = vues fixes de l'appli
import sys,json,time,random,os,numpy as np
n,k,lst,out,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5];mod=sys.argv[6] if len(sys.argv)>6 else None
sys.argv=['x','0','1','0','x','x']
from PIL import Image,ImageEnhance,ImageFilter
import jetons
from jetons import jet
from essai import rogne
def entier(im,z):
    w,h=im.size;M=int(max(w,h)*z);c=Image.new('RGB',(M,M),tuple(int(x) for x in np.asarray(im.resize((1,1),Image.BOX)).reshape(3)));c.paste(im,((M-w)//2,(M-h)//2));return c.resize((336,336),Image.BICUBIC)
def vue(f,g):
    im=rogne(Image.open(f).convert('RGB'))
    if mode=='e1':return entier(im,1)
    if mode=='e2':return entier(im,1.2)
    if mode=='c':w,h=im.size;m=min(w,h);return im.resize((336,336),Image.BICUBIC,box=((w-m)/2,(h-m)/2,(w+m)/2,(h+m)/2))
    R=random.Random(g)
    if R.random()<.5:  # léger recadrage : on garde au moins 70 % de chaque côté
        w,h=im.size;a,b=R.uniform(.7,1)*w,R.uniform(.7,1)*h;x,y=R.uniform(0,w-a),R.uniform(0,h-b);im=im.crop((int(x),int(y),int(x+a),int(y+b)))
    im=entier(im,R.choice([1,1,1.15,1.3,1.6]));im=im.rotate(R.uniform(-20,20),fillcolor=tuple(int(x) for x in np.asarray(im.resize((1,1),Image.BOX)).reshape(3)),resample=Image.BILINEAR) if R.random()<.4 else im
    im=im.rotate(90*R.randrange(4)) if R.random()<.6 else im;im=im.transpose(Image.FLIP_LEFT_RIGHT) if R.random()<.5 else im
    return ImageEnhance.Color(ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(R.uniform(.7,1.4))).enhance(R.uniform(.75,1.3))).enhance(R.uniform(.5,1.3))
L=json.load(open(lst))[n::k];V=np.lib.format.open_memmap(f'{out}-{n}.npy','w+','f2',(len(L),145,384));ok=np.zeros(len(L),bool);t=time.time()
for j,x in enumerate(L):
    try:V[j]=jet(vue(f'im/{x}.jpg',j*7+11+n));ok[j]=1
    except Exception as e:pass
    if j%200==199:print(j+1,len(L),round(time.time()-t),flush=True)
V.flush();json.dump(L,open(f'{out}-{n}.json','w'));np.save(f'{out}-{n}-ok.npy',ok);print('fini',flush=True)
