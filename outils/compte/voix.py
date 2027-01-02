# Écoute tous les sons de l'appli par tranches de 3 s : voix humaine, espèce attendue, et l'espèce la plus forte
import json,subprocess,numpy as np,onnxruntime as rt,time,os
R='/home/claude/aelivenn.github.io/';S=json.load(open(R+'donnees/sons.json'));C={str(r[0]):r for r in json.load(open(R+'donnees/catalogue.json'))['e']}
L=[l.strip().split('_')[0] for l in open('labels.txt')];ix={l:i for i,l in enumerate(L)};H=ix['Human vocal']
o=rt.SessionOptions();o.intra_op_num_threads=1;s=rt.InferenceSession('i8.onnx',o,providers=['CPUExecutionProvider']);e=s.get_inputs()[0].name
vu={json.loads(l)[0] for l in open('voix.jsonl')} if os.path.exists('voix.jsonl') else set();f=open('voix.jsonl','a',buffering=1);n=0
ICI={str(i) for i in json.load(open('../ici.json'))}
for i,l in sorted(S.items(),key=lambda x:x[0] not in ICI):
    for x in l:
        k=str(x['i'])
        if k in vu:continue
        u=R+x['loc'] if 'loc' in x else x['f'];q=f'/tmp/v_{os.getpid()}'
        if 'loc' not in x:
            if subprocess.run(['curl','-s','-f','-m','60','-o',q,u]).returncode:f.write(json.dumps([k,i,'injoignable'])+'\n');continue
            u=q
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-t','150','-i',u,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4')
        if len(a)<4800:f.write(json.dumps([k,i,'vide'])+'\n');continue
        P=[]
        for d in range(0,max(1,len(a)-48000),144000):
            y=a[d:d+144000];P.append(s.run(None,{e:np.pad(y,(0,144000-len(y)))[None]})[0][0])
        P=np.array(P);P=1/(1+np.exp(-P)) if P.max()>1.01 or P.min()<0 else P;m=P.max(0);la=C[i][1] if i in C else '';me=ix.get(la);t=np.argsort(-m)[:3]
        f.write(json.dumps([k,i,round(float(m[H]),3),[round(float(v),2) for v in P[:,H]],None if me is None else round(float(m[me]),3),[[L[j],round(float(m[j]),2)] for j in t],round(len(a)/48000,1)])+'\n');n+=1
        if n%50==0:print(n,flush=True)
print('FINI',flush=True)
