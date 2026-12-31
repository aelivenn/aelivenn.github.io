# planche : python3 pl.py nom kind tri n
import json,sys,numpy as np,io,requests
sys.path.insert(0,'/home/claude/travail/beau')
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
S=requests.Session()
def planche(L,nom,W=112,N=20):
    # L : [(id, ext, étiquette)]
    def g(x):
        try:a=Image.open(io.BytesIO(S.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{x[0]}/small.{x[1]}',timeout=30).content)).convert('RGB');a.thumbnail((W-2,W-13));return a
        except Exception:return None
    with T(12) as e:I=list(e.map(g,L))
    im=Image.new('RGB',(N*W,-(-len(L)//N)*W),'white');d=ImageDraw.Draw(im)
    for n,(x,a) in enumerate(zip(L,I)):
        if a:im.paste(a,(n%N*W,n//N*W))
        d.text((n%N*W+1,n//N*W+W-12),f'{n+1} {x[2]}'[:18],fill='black')
    im.save(f'/home/claude/travail/beau/{nom}.jpg',quality=82);json.dump(L,open(f'/home/claude/travail/beau/{nom}.json','w'))
