import json,sys,numpy as np,onnxruntime as rt,os,time
from PIL import Image,ImageOps
q=sys.argv[1];mod={'fin':'../modele/int8.onnx','vite':'../modele/b1/i8.onnx'}[q];L=json.load(open('L.json'));o=rt.SessionOptions();o.intra_op_num_threads=int(sys.argv[2]);s=rt.InferenceSession(mod,o,providers=['CPUExecutionProvider']);n=s.get_inputs()[0].name
mu=np.array([.48145466,.4578275,.40821073],'f4');sd=np.array([.26862954,.26130258,.27577711],'f4');F={};t=time.time()
def v(im,z):
    w,h=im.size;m=min(w,h)
    if z=='tout':
        M=max(w,h);c=Image.new('RGB',(M,M),(122,116,104));c.paste(im,((M-w)//2,(M-h)//2));c=c.resize((224,224),Image.BICUBIC)
    else:k=m*z;c=im.resize((224,224),Image.BICUBIC,box=((w-k)/2,(h-k)/2,(w+k)/2,(h+k)/2))
    e=s.run(None,{n:((np.asarray(c,'f4')/255-mu)/sd).transpose(2,0,1)[None]})[0][0];return e/np.linalg.norm(e)
E=[];I=[]
for j,x in enumerate(L):
    f=f"im/{x['p']}.jpg"
    if not os.path.exists(f):continue
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');E.append([v(im,1),v(im,.6),v(im,'tout')]);I.append(j)
    if j%50==0:print(j,round(time.time()-t),flush=True)
np.savez(f'emb-{q}.npz',E=np.array(E,'f4'),I=np.array(I));print('FINI',len(I))
