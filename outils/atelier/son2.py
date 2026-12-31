import json,os,subprocess,sys,time,re,urllib.request,array,numpy as np;sys.path.insert(0,'/home/claude/travail')
import emb
A='/home/claude/aelivenn.github.io/';os.chdir(A);R=json.load(open('/home/claude/travail/verif/sons1.json'));NOM={t:i for i,t in json.load(open('donnees/oiseaux-ia.json'))};S=emb.session();inp=S.get_inputs()[0].name
def lic(k):m=re.search(r'licenses/(by[a-z-]*)/',(k or '').lower());return 'cc-'+m[1] if m else 'cc0' if 'publicdomain' in (k or '') else None
D={};L={}
for i,r in R.items():
    I=[s for s in r['s'] if s['s']=='iNaturalist' and lic(s['k']) and 'nd' not in lic(s['k'])][:9];ok=[]
    for s in I:
        n=re.search(r'sounds/(\d+)',s['u'])[1];out=f'sons/{n}.mp3';tmp='/tmp/s.bin'
        try:
            open(tmp,'wb').write(urllib.request.urlopen(urllib.request.Request(s['u'],headers={'User-Agent':'Aelivenn/1.0'}),timeout=60).read());time.sleep(.6)
            a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',tmp,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,timeout=120).stdout,'f4')[:48000*90]
            if len(a)<48000:continue
            a=np.pad(a,(0,max(0,144000-len(a))));W=list(range(0,max(1,len(a)-143999),72000));p=[]
            for d in W:
                o=S.run(None,{inp:a[None,d:d+144000]})[0][0];p.append(float(1/(1+np.exp(-o[NOM[int(i)]]))) if int(i) in NOM else float(np.abs(a[d:d+144000]).mean()))
            k=int(np.argmax(p));ok.append((p[k],W[k]/48000,n,s,len(a)/48000));open(f'/tmp/s{n}.bin','wb').write(open(tmp,'rb').read())
        except Exception as x:print('ko',r['l'],repr(x)[:80])
        if sum(q[0]>.8 for q in ok)>=3 and int(i) in NOM or len(ok)>=4 and int(i) not in NOM:break
    ok.sort(key=lambda q:-q[0]);bon=[q for q in ok if int(i) not in NOM or q[0]>.35][:3]
    for p,t,n,s,dur in bon:
        deb=max(0,min(t-4,dur-20));subprocess.run(['ffmpeg','-v','error','-y','-ss',str(deb),'-t','20','-i',f'/tmp/s{n}.bin','-ac','1','-ar','44100','-af','highpass=f=90,loudnorm=I=-20:TP=-2:LRA=11,afade=t=in:d=0.15','-b:a','80k','-map_metadata','-1',f'sons/{n}.mp3'],check=True)
        D.setdefault(i,[]).append([int(i),f'sons/{n}.mp3',s['q'] or 'auteur non nommé',lic(s['k']),s['o'],round(p,2)])
    # liens vers les archives, écoutés directement à la source
    X=[s for s in r['s'] if s['s']!='iNaturalist' and lic(s['k'])];X.sort(key=lambda s:({'Tierstimmenarchiv, Museum für Naturkunde Berlin':1,'xeno-canto':0,'Observation.org':2}.get(s['s'],3)));v=set();l=[]
    if int(i) not in NOM or not bon:X.sort(key=lambda s:s['s'].startswith('xeno'))
    for s in X:
        if s['u'] in v or len(l)>=3:continue
        v.add(s['u']);l.append({'u':s['u'].replace('http://','https://'),'q':s['q'] or s['s'],'k':lic(s['k']),'s':s['s'],'o':s['o'] or s['u']})
    if l:L[i]=l
    print(r['f'] or r['l'],len(bon),[round(q[0],2) for q in ok[:3]],len(l),flush=True)
json.dump({'d':D,'l':L},open('/home/claude/travail/verif/sons2.json','w'),ensure_ascii=False);print('fini',len(D),sum(map(len,D.values())),len(L))
