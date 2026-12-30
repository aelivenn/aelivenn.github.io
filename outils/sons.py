"""Prépare des extraits courts (20 s au plus) à partir des enregistrements d'iNaturalist, pour l'écoute sans réseau.
L'extrait garde la partie la plus sonore ; seul le niveau est ajusté. Auteur et licence restent dans la fiche."""
import json,glob,os,subprocess,sys,time,requests,array,tempfile
S=requests.Session();S.headers['User-Agent']='AelivennApp/0.1 (https://github.com/aelivenn/aelivenn.github.io)'
N=int(sys.argv[1]) if len(sys.argv)>1 else 3
for f in sorted(glob.glob('donnees/fiches/[0-9]*.json')):
    d=json.load(open(f)); L=(d.get('sons') or {}).get('liste') or []; n=0; ch=False
    for s in L:
        if n>=N: break
        out=f"sons/{s['i']}.mp3"
        if os.path.exists(out): 
            n+=1
            if s.get('loc')!=out: s['loc']=out; ch=True
            continue
        if s.get('ko'): continue
        try:
            r=S.get(s['f'],timeout=90); time.sleep(1); assert r.status_code==200 and len(r.content)<60e6
            with tempfile.NamedTemporaryFile(suffix='.bin') as t:
                t.write(r.content);t.flush()
                p=subprocess.run(['ffmpeg','-v','error','-i',t.name,'-ac','1','-ar','8000','-af','highpass=f=250','-f','s16le','-'],capture_output=True,timeout=120).stdout
                a=array.array('h',p[:len(p)//2*2]); assert len(a)>8000
                e=[sum(abs(x) for x in a[i:i+8000:7]) for i in range(0,len(a)-7999,8000)]; W=20
                deb=0 if len(e)<=W else max(range(len(e)-W+1),key=lambda i:sum(e[i:i+W]))
                subprocess.run(['ffmpeg','-v','error','-y','-ss',str(deb),'-t',str(W),'-i',t.name,'-ac','1','-ar','44100','-af','highpass=f=90,loudnorm=I=-20:TP=-2:LRA=11,afade=t=in:d=0.15','-b:a','80k','-map_metadata','-1',out],check=True,timeout=180)
            s['loc']=out;n+=1;ch=True
        except Exception as x: s['ko']=1;ch=True;print('ko',d['l'],s['i'],repr(x)[:120],flush=True)
    if ch: L.sort(key=lambda s:0 if s.get('loc') else 1); json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
    print(d['l'],n,flush=True)
print('FINI')
