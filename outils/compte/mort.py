# Écarte des galeries les animaux morts, piégés, pêchés, épinglés, tenus en main, les dessins. Lit gal.json au fil de l'eau.
import json,sys,os,time,re,numpy as np
src=open('c.py').read().split("B=['a wide")[0];exec(src)
V=['a photo of a wild animal in nature','a photo of a bird perched on a branch','a photo of a bird flying','a photo of a bird on the water','a photo of a mammal standing','a close-up photo of a live animal','a photo of a lizard on a rock','a photo of a snake on the ground','a photo of a frog','a photo of an insect on a leaf','a photo of an insect on a flower','a photo of a spider on its web','a photo of a snail','a photo of a beetle on the ground','a photo of an animal at night','a photo of an animal underwater','a photo of a bat hanging from a cave ceiling']
N=['a photo of a dead animal','a photo of a dead bird lying on the ground','roadkill on a road','a bloody carcass','a skull or bones of an animal','a pinned insect specimen in a museum','a museum specimen with a label','a taxidermy animal','a hunter posing with a dead animal','a fisherman holding a fish','a fish on a hook','a person holding an animal in the hand','a hand holding a small bird','an animal caught in a trap or a net','a drawing or illustration of an animal','animal tracks in the mud','animal droppings','a feather on the ground','a white studio background specimen','a distribution map']
o=ort.SessionOptions();o.intra_op_num_threads=1;t=ort.InferenceSession('text_model_quantized.onnx',o,providers=['CPUExecutionProvider']);J2=V;
VOC=json.load(open('tokenizer.json'))['model']['vocab']
def tok2(s):
    global V
    k=V;V=VOC;r=tok(s);V=k;return r
E=[]
for s in J2+N:
    v=t.run(['text_embeds'],{t.get_inputs()[0].name:np.array([tok2(s)],'i8')})[0][0];E.append(v/np.linalg.norm(v))
E=np.array(E);nv=len(J2);ses=ort.InferenceSession('vision_model_quantized.onnx',o,providers=['CPUExecutionProvider']);mu=np.array([.48145466,.4578275,.40821073],'f4');sd=np.array([.26862954,.26130258,.27577711],'f4');L=threading.local()
def note(a):
    w,h=a.size;z=max(w,h);p=Image.new('RGB',(z,z),tuple(int(x) for x in np.asarray(a).mean((0,1))));p.paste(a,((z-w)//2,(z-h)//2));a=p.resize((224,224),Image.BICUBIC);v=ses.run(['image_embeds'],{'pixel_values':((np.asarray(a,'f4')/255-mu)/sd).transpose(2,0,1)[None]})[0][0];v/=np.linalg.norm(v);z=100*E@v;p=np.exp(z-z.max());p/=p.sum();return round(float(p[nv:].sum()),3),int(p[nv:].argmax())
def g(x):
    s=getattr(L,'s',None) or requests.Session();L.s=s
    try:return x,Image.open(io.BytesIO(s.get(f"https://inaturalist-open-data.s3.amazonaws.com/photos/{x[0]}/small.{x[1]}",timeout=30).content)).convert('RGB')
    except Exception:return x,None
A='/home/claude/aelivenn.github.io/donnees/';C=json.load(open(A+'catalogue.json'));M=json.load(open(A+'monde.json'));BET=[0,1,2,3];PET=[5,6,7,12]
ordre=[i for i in json.load(open('../ici.json')) if i in {r[0] for r in C['e'] if r[3] not in (8,9,10,11)}]
vu={json.loads(l)[0] for l in open('mort.jsonl')} if os.path.exists('mort.jsonl') else set();f=open("mort.jsonl","a",buffering=1);t0=time.time();n=0;fait=set();k=int(sys.argv[1])
while 1:
    G=json.load(open('/home/claude/travail/compte/gal.json')) if 1 else 0;todo=[i for j,i in enumerate(ordre) if j%2==k and str(i) in G and i not in fait]
    if not todo:
        if 'FINI' in open('/home/claude/travail/compte/gal.log').read():break
        time.sleep(20);continue
    with T(6) as ex:
        for b in range(0,min(len(todo),1200),30):
            l=todo[b:b+30];im=[p for i in l for p in G[str(i)][:9] if p[0] not in vu]
            for x,a in ex.map(g,im):
                if a is not None:f.write(json.dumps([x[0],*note(a)])+'\n');vu.add(x[0]);n+=1
            fait.update(l);f.flush()
    print(n,len(fait),round(time.time()-t0),flush=True)
print('FINI')
