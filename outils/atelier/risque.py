"""Choisit pour chaque espèce du monde une photo libre où l'animal est vivant et dans la nature. Les cas douteux partent sur des planches à regarder."""
import sys,os,json,time;os.chdir('/home/claude/travail/clip');sys.path.insert(0,'.')
import re
src=open('c.py').read();src=src[:src.index("if __name__")]
B=['a photo of a live wild bird perched on a branch','a photo of a bird flying','a photo of a bird on water','a photo of a wild mammal in nature','a photo of a monkey in a tree','a photo of a bat hanging','a photo of a live snake on the ground','a photo of a lizard on a rock','a photo of a turtle','a photo of a live frog','a photo of an insect on a leaf','a photo of a butterfly on a flower','a photo of a spider in its web','a photo of a snail','a photo of a fish swimming underwater','a photo of a sea creature underwater','a photo of coral','a photo of a jellyfish','a photo of a seashell on a rock','a photo of a crab','a photo of a whale or dolphin in the sea','a photo of a beetle']
N=['a photo of a dead bird','a photo of a dead animal lying on the ground','roadkill on a road','a hunter posing with a dead animal','a fisherman holding a caught fish','a person holding an animal in their hands','a hand holding a bird','a skull or bones','a museum specimen','a pinned insect in a collection box','a stuffed taxidermy animal','a dead fish on a table','a carcass with blood','a bloody wound','feathers on the ground','animal tracks in mud','an animal in a trap or a net','a drawing or an illustration','a person','a horse','a cow or a sheep','a dead sea animal washed up on the beach','a dead bat or mouse on the floor','a snake with a crushed head']
src=re.sub(r"^B=\[.*$","B="+repr(B),src,flags=re.M);src=re.sub(r"^N=\[.*$","N="+repr(N),src,flags=re.M);exec(src)
LI={'cc0','cc-by','cc-by-sa','cc-by-nc','cc-by-nc-sa'};INF=json.load(open('../plus/inf.json'));SO='../plus/portraits.jsonl';fait={json.loads(l)['i'] for l in open(SO)} if os.path.exists(SO) else set();out=open(SO,'a')
def ok(t):x=INF.get(str(t['i']));return x and (x[0]>=140 or x[1]>=3 or x[4] and t['g'] not in('Aves','Mammalia','Reptilia','Amphibia','Actinopterygii'))
def choix(t):
    P=[p for p in t['p'] if p[3] in LI and p[6]][:5]
    if not P:return None
    if t['g'] in('Plantae','Fungi','Chromista'):return {'i':t['i'],'p':P[0],'r':-1}
    m=None
    for p in P[:3]:
        x,im=g(p)
        if im is None:continue
        b,_=note(im);r=round(1-b,3)
        if m is None or r<m['r']:m={'i':t['i'],'p':p,'r':r}
        if r<.12:break
    return m
pos=0;k=0;t0=time.time()
with T(6) as e:
    while True:
        with open('../plus/taxa.jsonl') as f:
            f.seek(pos);LI2=[]
            while len(LI2)<240:
                q=f.tell();l=f.readline()
                if not l.endswith('\n'):f.seek(q);break
                LI2.append(json.loads(l))
            pos=f.tell()
        if not LI2:
            if 'fini' in open('../plus/r1.log').read():break
            time.sleep(10);continue
        for m in e.map(choix,[t for t in LI2 if t['i'] not in fait and ok(t)]):
            if m:out.write(json.dumps(m,ensure_ascii=False)+'\n');k+=1
        out.flush();print(k,pos,round(time.time()-t0),flush=True)
print('termine')
