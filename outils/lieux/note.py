import os,sys,json,io,time,threading,numpy as np,requests
os.chdir('/home/claude/travail/clip');src=open('c.py').read().split("B=['a wide")[0];exec(src)
P=['a bird nest in a tree','a bird nest with eggs on the ground','a hole in a tree trunk','an animal burrow entrance in the ground','a molehill, a mound of dirt','a spider web','a cocoon or silk case on a leaf','a mud nest on a wall or ceiling','a beaver lodge or a pile of branches in the water','a floating nest on the water','a rolled leaf shelter','holes in a sand bank','a gall on a leaf','a big platform nest of sticks','a nest box on a tree','a paper wasp nest','an ant hill']
N=['a dead animal','a hand holding something','a person','a close-up portrait of an animal','an animal standing','a blurry photo','animal droppings','animal footprints','a bird on a branch','a feather','a screenshot','a black and white trail camera photo','a skull or bones','a drawing or a sign','a museum specimen']
o=ort.SessionOptions();o.intra_op_num_threads=1;t=ort.InferenceSession('text_model_quantized.onnx',o,providers=['CPUExecutionProvider']);v=ort.InferenceSession('vision_model_quantized.onnx',o,providers=['CPUExecutionProvider'])
E=[]
for s in P+N:
    k=tok('a photo of '+s[2:] if s.startswith('a ') else s);r=t.run(None,{x.name:np.array([k]) if x.name=='input_ids' else np.ones((1,len(k)),'i8') for x in t.get_inputs()})
    e=next(x for x in r if x.ndim==2)[0];E.append(e/np.linalg.norm(e))
E=np.array(E);mo=np.array([.48145466,.4578275,.40821073]);sd=np.array([.26862954,.26130258,.27577711])
def vis(a):
    a=a.convert('RGB');w,h=a.size;c=min(w,h);a=a.crop(((w-c)//2,(h-c)//2,(w+c)//2,(h+c)//2)).resize((224,224),Image.BICUBIC);x=((np.asarray(a)/255.-mo)/sd).transpose(2,0,1)[None].astype('f4');r=v.run(None,{v.get_inputs()[0].name:x});e=next(y for y in r if y.ndim==2)[0];return e/np.linalg.norm(e)
S=requests.Session();F='../lieu/note.jsonl';vu=set(json.loads(l)[0] for l in open(F)) if os.path.exists(F) else set();f=open(F,'a');os.makedirs('../lieu/im',exist_ok=True)
def g(p):
    for e in range(3):
        try:
            r=S.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{p[0]}/small.{p[1]}',timeout=30)
            return p,Image.open(io.BytesIO(r.content)).convert('RGB') if r.ok else None
        except Exception:pass
    return p,None
W=T(6)
while 1:
    L=[json.loads(l) for l in open('../lieu/cands.jsonl')];n=[x for x in L if x[0] not in vu]
    if not n:
        if os.path.exists('../lieu/stop'):break
        time.sleep(20);continue
    for i,ph in n:
        vu.add(i);o=[]
        for p,a in W.map(g,ph):
            if a is None:continue
            s=100*E@vis(a);q=np.exp(s-s.max());q/=q.sum();o.append([p,round(float(q[:len(P)].sum()),3),(P+N)[int(q.argmax())]]);a.thumbnail((200,200));a.save(f'../lieu/im/{p[0]}.jpg',quality=80)
        f.write(json.dumps([i,o],ensure_ascii=False)+'\n');f.flush()
