"""Prépare un lot de fiches à contrôler : garde au plus 12 photos (sans indices) et fait les planches."""
import json,glob,io,subprocess,sys,requests
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image,ImageDraw
R='/home/claude/aelivenn.github.io/';ok=set(json.load(open(R+'donnees/fiches/liste.json')));ret=set(json.load(open(R+'donnees/photos-retirees.json')));IND=set(json.load(open(R+'donnees/indices-ok.json')))
try:vu=set(json.load(open('vus.json')))
except Exception:vu=set()
M={'portrait':4,'mâle':2,'femelle':2,'jeune':2,'adulte':2};L=[];F=[]
for f in sorted(glob.glob(R+'donnees/fiches/[0-9]*.json')):
    d=json.load(open(f))
    if d['i'] in ok or d['i'] in vu or d['g'] in('Actinopterygii',):continue
    n={};g=[]
    for p in d['photos'] or []:
        c=p['c']
        if p['i'] in ret:continue
        if c in M:
            n[c]=n.get(c,0)+1
            if n[c]<=M[c]:g.append(p);L.append([d['i'],d['f'] or d['l'],p])
        elif p['i'] in IND or c=='mue':g.append(p)
    F.append([d['i'],[p['i'] for p in g]])
json.dump([F,[[a,p['i']] for a,_,p in L]],open('lot.json','w'));print(len(F),'fiches',len(L),'photos')
S=requests.Session()
def g(x):
    p=x[2]
    try:return Image.open(io.BytesIO(S.get(f"https://inaturalist-open-data.s3.amazonaws.com/photos/{p['i']}/small.{p['e']}",timeout=40).content)).convert('RGB')
    except Exception:return Image.new('RGB',(9,9),'red')
with T(14) as e:I=list(e.map(g,L))
W,H=13,9
for s in range(0,len(L),W*H):
    im=Image.new('RGB',(W*152,H*152),'white');d=ImageDraw.Draw(im)
    for i,(x,a) in enumerate(zip(L[s:s+W*H],I[s:s+W*H])):c=min(a.size);a=a.crop(((a.width-c)//2,(a.height-c)//2,(a.width+c)//2,(a.height+c)//2)).resize((150,150));im.paste(a,(i%W*152,i//W*152));d.rectangle((i%W*152,i//W*152,i%W*152+88,i//W*152+11),fill='white');d.text((i%W*152+1,i//W*152),f'{s+i} {x[1][:11]}',fill='red')
    im.save(f'lot{s//(W*H)}.png')
