# vue « entière » : toute la photo, plus ou moins reculée, tournée, lumière changée. python3 jetons2.py n k liste sortie fixe(0/1)
import sys,json,time,random,numpy as np
n,k,lst,out,fixe=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]);sys.argv=['x','0','1','0','x','x']
from PIL import Image,ImageEnhance
from jetons import jet
def entier(im,z):
    w,h=im.size;M=int(max(w,h)*z);c=Image.new('RGB',(M,M),tuple(int(x) for x in np.asarray(im.resize((1,1),Image.BOX)).reshape(3)));c.paste(im,((M-w)//2,(M-h)//2));return c.resize((336,336),Image.BICUBIC)
def vue(f,g):
    im=Image.open(f).convert('RGB')
    if fixe:return entier(im,1.2)
    R=random.Random(g);im=entier(im,R.uniform(1,1.7));im=im.rotate(90*R.randrange(4));im=im.transpose(Image.FLIP_LEFT_RIGHT) if R.random()<.5 else im
    return ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(R.uniform(.7,1.4))).enhance(R.uniform(.75,1.3))
L=json.load(open(lst))[n::k];V=np.zeros((len(L),145,384),'f2');ok=np.zeros(len(L),bool);t=time.time()
for j,x in enumerate(L):
    try:V[j]=jet(vue(f'im/{x}.jpg',j*7+3));ok[j]=1
    except Exception as e:pass
    if j%200==199:print(j+1,len(L),round(time.time()-t),flush=True)
np.save(f'{out}-{n}.npy',V);json.dump(L,open(f'{out}-{n}.json','w'));np.save(f'{out}-{n}-ok.npy',ok);print('fini',flush=True)
