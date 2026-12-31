import json,sys,io,urllib.request,concurrent.futures as cf
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
def une(x):
    pid,ext,lab=x
    for k in range(3):
        try:
            i=Image.open(io.BytesIO(urllib.request.urlopen(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{pid}/small.{ext}',timeout=30).read())).convert('RGB');i.thumbnail((190,170));return i
        except Exception:pass
    return Image.new('RGB',(190,170),'red')
def planche(L,out,C=9):
    R=-(-len(L)//C);o=Image.new('RGB',(C*194,R*192),'white');d=ImageDraw.Draw(o)
    with cf.ThreadPoolExecutor(12) as ex:
        for n,(x,i) in enumerate(zip(L,ex.map(une,L))):o.paste(i,(n%C*194+2,n//C*192));d.text((n%C*194+3,n//C*192+172),f'{n+1} {x[2]}'[:27],fill='black',font=F)
    o.save(out,quality=82)
if __name__=='__main__':
    C=json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'));NV={}
    for l in open('neufs.jsonl'):
        j=json.loads(l)
        if j['c']:NV[j['t']]=j['c'][0]
    V=[r for r in C['e'] if C['g'][r[3]] in sys.argv[1].split(',') and r[9]];V.sort(key=lambda r:(r[3],r[4][2:],r[1]));print(len(V));T=[]
    import os
    for n in range(0,len(V),63):
        L=[(NV[r[0]][0],NV[r[0]][1],'*'+(r[2] or r[1])) if r[0] in NV else (r[9][0],r[9][1],r[2] or r[1]) for r in V[n:n+63]];planche(L,f'{sys.argv[2]}{n//63+1}.jpg');T.append([[r[0],r[2] or r[1],l[0]] for r,l in zip(V[n:],L)])
    json.dump(T,open(sys.argv[2]+'.json','w'),ensure_ascii=False);print(len(T))
