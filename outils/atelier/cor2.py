import json,io,requests
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw,ImageOps
R=[r for r in json.load(open('coraux.json')) if r['c']];S=requests.Session();W=128;N=17
def g(c):
    try:return ImageOps.fit(Image.open(io.BytesIO(S.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{c[0]}/small.{c[1]}',timeout=30).content)).convert('RGB'),(W-2,W-14))
    except Exception:return None
F=[(r,c) for r in R for c in r['c'][:6]]
with T(12) as e:I=list(e.map(lambda x:g(x[1]),F))
P=[];k=0
rows=[]
for r in R:
    m=len(r['c'][:6]);rows.append((r,I[k:k+m],k));k+=m
par=3;H=12
for q in range(0,len(rows),par*H):
    im=Image.new('RGB',(par*6*W,H*W),'white');d=ImageDraw.Draw(im)
    for n,(r,a,k0) in enumerate(rows[q:q+par*H]):
        for j,b in enumerate(a):
            x=(n%par*6+j)*W;y=n//par*W
            if b:im.paste(b,(x,y))
            d.text((x+2,y+W-13),f"{q+n+1}.{j+1}"+(' '+r['la'][:12] if j==0 else ''),fill='black')
    im.save(f'cor{q//(par*H)}.jpg',quality=80)
print(len(rows),len(json.load(open('coraux.json'))))
