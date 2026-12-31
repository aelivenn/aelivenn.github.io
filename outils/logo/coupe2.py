import json,io,requests,numpy as np,cv2
from PIL import Image,ImageOps
exec(open('coupe.py').read().split("C=[(")[0].replace("print(n.shape)",""))
H=json.load(open('vrai/hir.json'));T=[]
def prend(x):
    for t in('original','large'):
        try:a=ImageOps.exif_transpose(Image.open(io.BytesIO(requests.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{x[0]}/{t}.{x[1]}',timeout=90).content))).convert('RGB');a.thumbnail((2400,2400));return a
        except Exception:pass
for i in(49,58-0,8,28,32,95,88,17):
    a=prend(H[i]);m=masque(a);b=m.point(lambda v:255 if v>90 else 0).getbbox();x0,y0,x1,y1=b;q=int(max(x1-x0,y1-y0)*.25);cr=(max(0,x0-q),max(0,y0-q),min(a.width,x1+q),min(a.height,y1+q));a2=a.crop(cr);m2=masque(a2);a2.putalpha(m2);b=m2.point(lambda v:255 if v>90 else 0).getbbox();c=a2.crop(b);c.save(f'vrai/h{i}.png');print(i,a.size,c.size,H[i][2:5]);T.append(c)
V=Image.new('RGB',(4*460,2*400),(250,248,242))
for q,c in enumerate(T):c=c.copy();c.thumbnail((440,380));V.paste(c,(q%4*460+10,q//4*400+10),c)
V.save('vrai/coupes2.jpg',quality=90)
