# empreintes de DINOv2 par morceaux : python3 jetons.py n k vue(0 centre,1 hasard) liste.json
import sys,json,os,time,numpy as np,random,onnxruntime as rt
from PIL import Image
n,k,vue,lst,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
o=rt.SessionOptions();o.intra_op_num_threads=1;s=rt.InferenceSession('m/dino-s8.onnx',o)
MS=(np.array([.485,.456,.406],'f4'),np.array([.229,.224,.225],'f4'))
def carre(f,vue,seed):
    im=Image.open(f).convert('RGB');w,h=im.size;m=min(w,h);R=random.Random(seed)
    if vue==0:z=1;cx,cy=w/2,h/2
    else:z=R.uniform(.5,.85);c=m*z;cx=w/2+R.uniform(-.5,.5)*(w-c)*.6;cy=h/2+R.uniform(-.5,.5)*(h-c)*.6
    c=m*z;im=im.resize((336,336),Image.BICUBIC,box=(cx-c/2,cy-c/2,cx+c/2,cy+c/2))
    if vue:
        im=im.rotate(90*R.randrange(4))
        if R.random()<.5:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    return im
def jet(im):
    x=((np.asarray(im,'f4')/255-MS[0])/MS[1]).transpose(2,0,1)[None].astype('f4');h=s.run(None,{'pixel_values':x})[0][0];g=h[1:].reshape(12,2,12,2,384).mean((1,3)).reshape(144,384);return np.concatenate([h[:1],g]).astype('f2')
if __name__=='__main__':
    L=json.load(open(lst))[n::k];V=np.zeros((len(L),145,384),'f2');ok=np.zeros(len(L),bool);t=time.time()
    for j,x in enumerate(L):
        try:V[j]=jet(carre(x if isinstance(x,str) else f'im/{x}.jpg',vue,j*7+vue));ok[j]=1
        except Exception as e:pass
        if j%200==199:print(j+1,len(L),round(time.time()-t),flush=True)
    np.save(f'{out}-{n}.npy',V);json.dump([x for x in L],open(f'{out}-{n}.json','w'));np.save(f'{out}-{n}-ok.npy',ok);print('fini',flush=True)
