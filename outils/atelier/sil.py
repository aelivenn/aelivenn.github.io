import onnxruntime as rt,numpy as np,io,requests,time,sys
from PIL import Image
class Sil:
    def __init__(z,nom,t,mo,ec,th=2):
        o=rt.SessionOptions();o.intra_op_num_threads=th;o.enable_cpu_mem_arena=False;z.s=rt.InferenceSession('/home/claude/travail/modele/sil/'+nom+'.onnx',o,providers=['CPUExecutionProvider']);z.n=z.s.get_inputs()[0].name;z.t=t;z.mo=np.array(mo);z.ec=np.array(ec);z.o=z.s.get_outputs()[0].name
    def __call__(z,im):
        a=np.asarray(im.resize((z.t,z.t),Image.BICUBIC))/255.;a=((a-z.mo)/z.ec).transpose(2,0,1)[None].astype('f4');m=z.s.run([z.o],{z.n:a})[0][0,0];m=(m-m.min())/(m.max()-m.min()+1e-6);return Image.fromarray((m*255).astype('u1')).resize(im.size)
isnet=lambda th=2:Sil('isnet-general-use',1024,[.5]*3,[1]*3,th)
u2=lambda th=2:Sil('u2net',320,[.485,.456,.406],[.229,.224,.225],th)
