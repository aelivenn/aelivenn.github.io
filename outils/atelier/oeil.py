# Deuxième avis : BioCLIP rapide sur chaque photo principale, comparé au nom de sa fiche.
import glob,re,json,os,io,sys,time,numpy as np,urllib.request,concurrent.futures as cf,onnxruntime as rt
from PIL import Image
A='/home/claude/aelivenn.github.io/ia/'
def asm(n):return b''.join(open(f,'rb').read() for f in sorted(glob.glob(A+n+'-[0-9]*.bin'),key=lambda f:int(re.search(r'-(\d+)\.bin',f)[1])))
def table(n):
    b=asm(n);k,d=np.frombuffer(b,'<u4',2);k=int(k);d=int(d);return np.frombuffer(b,'<u4',k,8),np.frombuffer(b,'<f4',k,8+4*k),np.frombuffer(b,'i1',k*d,8+8*k).reshape(k,d)
T=[table('vfaune'),table('vflore')];ids=np.concatenate([t[0] for t in T]);M=np.concatenate([t[2]*t[1][:,None] for t in T]).astype('f4');ids,u=np.unique(ids,return_index=True);M=M[u];pos={int(i):k for k,i in enumerate(ids)};print(M.shape,flush=True)
o=rt.SessionOptions();o.intra_op_num_threads=2;S=rt.InferenceSession(asm('vite'),o,providers=['CPUExecutionProvider']);nom=S.get_inputs()[0].name
MO=np.array([.48145466,.4578275,.40821073],'f4');EC=np.array([.26862954,.26130258,.27577711],'f4')
def im(p):
    for k in range(4):
        try:
            b=urllib.request.urlopen(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{p[0]}/small.{p[3]}',timeout=30).read();i=Image.open(io.BytesIO(b)).convert('RGB');s=224/min(i.size);i=i.resize((max(224,round(i.width*s)),max(224,round(i.height*s))),Image.BICUBIC);l,h=(i.width-224)//2,(i.height-224)//2
            return ((np.asarray(i.crop((l,h,l+224,h+224)),'f4')/255-MO)/EC).transpose(2,0,1)
        except Exception as e:x=e;time.sleep(k)
    return str(x)
if __name__=='__main__':
    P=[p for p in json.load(open('liens.json')) if p[2] in 'pm'];F='avis.jsonl';fait={json.loads(l)[0] for l in open(F)} if os.path.exists(F) else set();P=[p for p in P if p[0] not in fait];print(len(P),flush=True);t=time.time()
    with open(F,'a') as f,cf.ThreadPoolExecutor(16) as ex:
        for k in range(0,len(P),64):
            L=P[k:k+64];I=list(ex.map(im,L))
            for p,i in zip(L,I):
                if isinstance(i,str):f.write(json.dumps([p[0],p[1],p[2],None,i[:60]])+'\n');continue
                e=S.run(None,{nom:i[None].astype('f4')})[0].reshape(-1);e/=np.linalg.norm(e);s=100*(M@e);q=pos.get(p[1]);r=int((s>s[q]).sum())+1 if q is not None else -1;t5=np.argsort(-s)[:3];z=np.exp(s-s.max());z/=z.sum()
                f.write(json.dumps([p[0],p[1],p[2],r,round(float(z[q]),4) if q is not None else None,[[int(ids[j]),round(float(z[j]),3)] for j in t5]])+'\n')
            f.flush()
            if k%1280==0:print(k,round(time.time()-t),flush=True)
    print('fini')
