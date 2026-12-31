import json,io,requests,numpy as np,onnxruntime as rt
from PIL import Image,ImageOps
D=json.load(open('vrai/c.json'));o=rt.SessionOptions();o.intra_op_num_threads=2;S=rt.InferenceSession('/home/claude/travail/modele/sil/isnet-general-use.onnx',o);n=S.get_inputs()[0];print(n.shape)
def masque(a):
    x=(np.asarray(a.resize((1024,1024),Image.BILINEAR),'f4')/255-.5).transpose(2,0,1)[None];m=S.run(None,{n.name:x})[0][0,0];m=(m-m.min())/(m.max()-m.min());return Image.fromarray((m*255).astype('u1')).resize(a.size,Image.BICUBIC)
C=[('renard',34),('renard',35),('hirondelle',29),('hirondelle',30),('sapin2',1),('sapin2',36),('papillon',7),('papillon',8),('champignon',15),('champignon',41),('champignon',3),('champignon',35),('saumon',18),('saumon',19),('saumon',20)]
T=[]
for k,i in C:
    x=D[k][i]
    for t in('original','large'):
        try:a=ImageOps.exif_transpose(Image.open(io.BytesIO(requests.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{x[0]}/{t}.{x[1]}',timeout=90).content))).convert('RGB');break
        except Exception:a=None
    a.thumbnail((2048,2048));m=masque(a);a.putalpha(m);b=m.point(lambda v:255 if v>60 else 0).getbbox();c=a.crop(b);c.save(f'vrai/{k}{i}.png');print(k,i,a.size,c.size,x[2],x[3],x[4],flush=True);T.append((f'{k}{i}',c))
V=Image.new('RGB',(5*360,3*330),(245,240,228))
for q,(t,c) in enumerate(T):
    c=c.copy();c.thumbnail((340,310));V.paste(c,(q%5*360+10,q//5*330+10),c)
V.save('vrai/coupes.jpg',quality=90)
