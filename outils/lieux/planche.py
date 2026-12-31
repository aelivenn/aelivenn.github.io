# planches à regarder : une ligne par espèce, 5 candidates numérotées
import json,sys
from PIL import Image,ImageDraw,ImageFont
C=json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'));N={r[0]:(r[2] or r[1]) for r in C['e']};K=json.load(open('lieu/construit.json'))
L=[json.loads(l) for l in open('lieu/note.jsonl')];ordre={i:k for k,i in enumerate(json.load(open('lieu/l1.json')))};L=sorted((x for x in L if x[0] in ordre),key=lambda x:ordre[x[0]])
n=sys.argv[1];P=24;I=json.load(open(f'lieu/lot{n}.json'));L=sorted((x for x in L if x[0] in I),key=lambda x:I.index(x[0]));F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13);o=Image.new('RGB',(5*150*2+20,12*165),'white');d=ImageDraw.Draw(o);Z=[]
for k,(i,ph) in enumerate(L[:P]):
    b=[p for p in sorted(ph,key=lambda p:-(p[1]+.05*min(p[0][5],4))) if p[1]>.25];vu={};c=[]
    for p in b:
        if vu.get(p[0][4],0)<2 and len(c)<5:c.append(p);vu[p[0][4]]=vu.get(p[0][4],0)+1
    X=(k//12)*770;Y=(k%12)*165;d.text((X+2,Y+1),f'{k} {N.get(i,K.get(str(i),[0,str(i)])[1])[:60]}',fill='black',font=F)
    for j,p in enumerate(c):
        try:a=Image.open(f'lieu/im/{p[0][0]}.jpg');a.thumbnail((148,145));o.paste(a,(X+j*150,Y+18))
        except Exception:pass
    Z.append([i,[p[0] for p in c]])
o.save(f'lieu/pl{n}.jpg',quality=82);json.dump(Z,open(f'lieu/pl{n}.json','w'))
