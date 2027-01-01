import sys,os,json,numpy as np,time;sys.path.insert(0,'.');sys.path.insert(0,'../clip')
import onnxruntime as ort
src=open('../clip/c.py').read();cwd=os.getcwd();os.chdir('../clip');exec(src[:src.index('B=[')]);ts=ort.InferenceSession('text_model_quantized.onnx');os.chdir(cwd)
Q=[('boue','a close-up photo of an animal footprint in mud'),('boue','a close-up photo of an animal track in wet soil'),('boue','a photo of animal footprints in sand'),('boue','a hoof print in the mud'),('boue','bird footprints in the mud'),
('neige','a close-up photo of an animal footprint in snow'),('neige','animal tracks in the snow'),('loin','a long trail of animal tracks across a snowy field'),('loin','a wide landscape photo'),
('autre','a photo of a gnawed tree trunk'),('autre','a photo of an animal'),('autre','a photo of animal droppings'),('autre','a photo of a hole in the ground'),('autre','a photo of a mound of earth'),('autre','a photo of disturbed soil in a meadow'),('autre','a photo of a path in the grass'),('autre','a photo of a pine cone'),('autre','a photo of bark scratched by an animal'),('autre','a photo of a nest'),('autre','a photo of a feather'),('autre','a photo of leaves'),('autre','a slime trail'),('autre','a photo of a dead animal')]
inp=[i.name for i in ts.get_inputs()];E=[]
for _,q in Q:
    t=tok(q);d={'input_ids':np.array([t],'i8')}
    if 'attention_mask' in inp:d['attention_mask']=np.ones((1,len(t)),'i8')
    E.append(ts.run(None,d)[0][0])
E=np.array(E);E/=np.linalg.norm(E,axis=1,keepdims=True)
from emb import Oeil,vues
O=json.load(open('obs.json'));C={};L=[]
for o in O:C.setdefault(o['c'],[]).append(o)
for c,l in C.items():
    k=1 if len(l)>350 else 3
    for o in l[:650]:L+=[(c,o['t'],o['o'],o['u'],o['eu'],*p) for p in o['p'][:k]]
n,k=int(sys.argv[1]),int(sys.argv[2]);e=Oeil('clip',1);R=[];t0=time.time()
for x in L[n::k]:
    f=f'im/{x[5]}.jpg'
    if not os.path.exists(f):continue
    try:v=e(vues(f,224,e.ms,(1,))[0])
    except Exception:continue
    v=v/np.linalg.norm(v);s=np.exp(100*(E@v));s/=s.sum();g={}
    for (a,_),p in zip(Q,s):g[a]=round(g.get(a,0)+float(p),3)
    R.append([*x,g])
json.dump(R,open(f'tri{n}.json','w'));print(len(R),round(time.time()-t0))
