# Contrôle de TOUS les sons de l'appli : voix humaine (Silero, BirdNET), machines (YAMNet, BirdNET), son étouffé, animal bien présent.
import json,glob,subprocess,time,urllib.request,os,sys,numpy as np,onnxruntime as rt,emb
from concurrent.futures import ThreadPoolExecutor
A='/home/claude/aelivenn.github.io/';S=emb.session();inp=S.get_inputs()[0].name;NOM={t:i for i,t in json.load(open(A+'donnees/oiseaux-ia.json'))+json.load(open(A+'donnees/oiseaux-monde.json'))}
o=rt.SessionOptions();o.intra_op_num_threads=2;V=rt.InferenceSession('oreille2/vad.onnx',o);Y=rt.InferenceSession('oreille2/yamnet.onnx',o)
YC=[l.rstrip('\n').split(',',2)[2].strip('"') for l in open('oreille2/yamnet_class_map.csv')][1:]
G={'voix':['Speech','Child speech, kid speaking','Conversation','Narration, monologue','Babbling','Speech synthesizer','Shout','Whispering','Laughter','Singing','Male speech, man speaking','Female speech, woman speaking','Cough','Baby laughter','Children shouting','Walk, footsteps','Breathing'],
'machine':['Printer','Engine','Vehicle','Car','Motor vehicle (road)','Truck','Bus','Motorcycle','Train','Aircraft','Fixed-wing aircraft, airplane','Helicopter','Mechanical fan','Air conditioning','Sewing machine','Tools','Power tool','Drill','Chainsaw','Lawn mower','Typing','Computer keyboard','Telephone','Music','Radio','Television','Camera','Single-lens reflex camera','Beep, bleep','Vacuum cleaner','Alarm','Siren','Buzzer','Clicking','Mechanisms','Sawing','Hammer','Jackhammer','Static','White noise','Hum','Mains hum','Gunshot, gunfire'],'vent':['Wind','Wind noise (microphone)','Rain','Raindrop','Stream','Water','Waterfall','Ocean']}
G={k:[(i,YC[i]) for i in range(len(YC)) if YC[i] in v] for k,v in G.items()};print({k:len(v) for k,v in G.items()},flush=True)
LB=[l.strip().split('_')[-1] for l in open('birdnet/labels.txt')];HB={n:LB.index(n) for n in('Human vocal','Human non-vocal','Human whistle','Engine','Noise','Power tools','Siren','Gun','Dog','Fireworks') if n in LB}
C=json.load(open(A+'donnees/catalogue.json'));B={r[0]:(r[1],C['g'][r[3]]) for r in C['e']};L={}
for p in glob.glob(A+'donnees/fiches/[0-9]*.json'):
    d=json.load(open(p))
    for s in (d.get('sons') or {}).get('liste',[]):L[str(s['i'])]=(d['i'],A+s['loc'] if s.get('loc') else s['f'])
for s in json.load(open(A+'donnees/jeux.json'))['sons']:L.setdefault(s[1].split('/')[-1].split('.')[0],(s[0],A+s[1]))
OUT='cris/audit.jsonl'
if len(sys.argv)>1:OUT,L=sys.argv[2],{str(a):(b,c) for a,b,c in json.load(open(sys.argv[1]))}
elif os.path.exists(OUT):
    g=[l for l in open(OUT) if '"ko"' not in l];open(OUT,'w').writelines(g)
vu={json.loads(l)['i'] for l in open(OUT)} if os.path.exists(OUT) else set();T=[(i,)+v for i,v in L.items() if i not in vu];T.sort(key=lambda t:t[2].startswith('http'));print(len(L),len(T),flush=True)
def prend(t):
    for k in range(2):
        try:
            b=open(t[2],'rb').read() if not t[2].startswith('http') else urllib.request.urlopen(urllib.request.Request(t[2],headers={'User-Agent':'Aelivenn/1.0'}),timeout=60).read()
            f=f'/tmp/aud{t[0]}.bin';open(f,'wb').write(b);r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-t','60','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,timeout=60).stdout,'f4');os.remove(f);return r
        except Exception:time.sleep(2)
def juge(a,t):
    r={'i':t[0],'t':t[1],'d':round(len(a)/48000,1)};pk=float(np.abs(a).max()) or 1;n=a/pk
    w=np.array([n[i:i+3] .mean() for i in range(0,len(n)-2,3)],'f4') if 0 else n[:len(n)//3*3].reshape(-1,3).mean(1).astype('f4')
    # Silero : tranches de 512 à 16 kHz avec 64 de contexte
    st=np.zeros((2,1,128),'f4');cx=np.zeros(64,'f4');P=[]
    for k in range(0,len(w)-511,512):
        x=np.concatenate([cx,w[k:k+512]])[None];y,st=V.run(None,{'input':x,'state':st,'sr':np.array(16000,'i8')});P.append(float(y[0,0]));cx=w[k+448:k+512]
    P=np.array(P or [0]);r['vad']=[round(float((P>.6).mean()*len(P)*.032),2),round(float(np.sort(P)[-max(1,int(.02*len(P))):].mean()),2)]
    y=Y.run(None,{'waveform':w if len(w)>16000 else np.pad(w,(0,16000-len(w)))})[0]
    for k,v in G.items():
        q=y[:,[i for i,_ in v]];m=q.max(0);j=int(m.argmax());r[k]=[round(float(m[j]),2),v[j][1],int((q.max(1)>.3).sum())]
    r['an']=round(float(np.median(y[:,[i for i,c in enumerate(YC) if c in('Animal','Wild animals','Bird','Bird vocalization, bird call, bird song','Frog','Insect','Cricket','Owl','Hoot','Mammal','Chirp, tweet')]].max(1))),2)
    a=np.pad(n,(0,max(0,144000-len(n))));H={k:0 for k in HB};best=0;aut=0;autn='';k=NOM.get(t[1])
    for q in range(0,max(1,len(a)-143999),96000):
        z=S.run(None,{inp:a[None,q:q+144000]})[0][0];z=1/(1+np.exp(-z))
        for h,i in HB.items():H[h]=max(H[h],float(z[i]))
        if k is not None:best=max(best,float(z[k]))
        j=int(z.argmax())
        if z[j]>aut:aut=float(z[j]);autn=LB[j]
    r['bn']={h:round(v,2) for h,v in H.items() if v>.1};r['esp']=round(best,2) if k is not None else None;r['top']=[autn,round(aut,2)]
    # étouffé : jusqu'où montent les aigus, et combien l'animal dépasse du bruit
    F=np.abs(np.fft.rfft(np.stack([n[i:i+2048]*np.hanning(2048) for i in range(0,max(1,len(n)-2047),2048)][:1400]),axis=1))**2 if len(n)>=2048 else np.ones((1,1025));f=np.arange(1025)*48000/2048
    m=F.mean(0);c=np.cumsum(m)/m.sum();r['f95']=int(f[np.searchsorted(c,.95)]);fl=np.percentile(F,20,axis=0)+1e-12;pc=np.percentile(F,95,axis=0);s=10*np.log10(pc/fl);bd=(f>200)&(f<12000);r['snr']=round(float(np.sort(s[bd])[-40:].mean()),1);hi=f[(pc>pc.max()*1e-5)];r['coupe']=int(hi.max()) if len(hi) else 0;r['fort']=round(20*np.log10(pk),1);r['rms']=round(float(10*np.log10((n**2).mean()+1e-12)),1);r['sat']=round(float((np.abs(n)>.985).mean()),4)
    return r
with ThreadPoolExecutor(4) as X,open(OUT,'a') as O:
    for d in range(0,len(T),24):
        for t,a in zip(T[d:d+24],X.map(prend,T[d:d+24])):
            if a is None or len(a)<4800:O.write(json.dumps({'i':t[0],'t':t[1],'ko':1})+'\n');continue
            try:O.write(json.dumps(juge(a,t),ensure_ascii=False)+'\n')
            except Exception as x:print(t[0],repr(x)[:100],flush=True)
        O.flush()
        if d%240==0:print(d+24,len(T),time.strftime('%T'),flush=True)
print('fini')
