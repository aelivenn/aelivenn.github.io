import json,collections,subprocess,os,re
def charge(XC,juge,note,R):
    M={}
    for l in [*open('/home/claude/travail/xc/meta.jsonl'),*open('/home/claude/travail/xc/meta2.jsonl')]:
        r=json.loads(l)
        for x in r['l']:M[x[0]]=x
    D=collections.defaultdict(list)
    for l in open('/home/claude/travail/xc/ecoute.jsonl'):
        x=json.loads(l)
        if 'ko' in x or juge(x) or x['c'] not in('ailes','bec','tambour') and (x['esp'] or 0)<.5:continue
        D[x['t'],x['c']].append((note(x),x))
    n=0
    for (t,c),L in D.items():
        L.sort(key=lambda z:-z[0]);aut=set()
        for _,x in L:
            m=M[x['i']];q=(m[2] or '?').strip()
            if q in aut:continue
            aut.add(q);f=f"sons/xc{x['i']}.ogg"
            if not os.path.exists(R+f):
                # même volume partout, coupe douce : extrait de 14 s au plus
                p=subprocess.run(['ffmpeg','-v','error','-y','-ss',str(x['s']),'-i',f"/home/claude/travail/xc/son/XC{x['i']}.ogg",'-t','14','-af','highpass=f=80,loudnorm=I=-20:TP=-2:LRA=11,afade=t=in:d=0.15','-ac','1','-ar','48000','-c:a','libopus','-b:a','48k',R+f],capture_output=True)
                if p.returncode or not os.path.exists(R+f) or os.path.getsize(R+f)<3000:print('ko',x['i'],p.stderr[:80]);continue
            k='cc0' if 'zero' in m[3] else 'cc-'+re.sub(r'/.*','',m[3]);XC[t][c].append({'i':f"xc{x['i']}",'loc':f,'q':q+', Xeno-canto','k':k,'o':f"https://xeno-canto.org/{x['i']}",'t':c});n+=1
            if len(XC[t][c])>=2:break
    print('xeno-canto',n,'sons',len(XC),'espèces')
    V={s['loc'] for a in XC.values() for b in a.values() for s in b}
    for f in os.listdir(R+'sons'):
        if f.startswith('xc') and 'sons/'+f not in V:os.remove(R+'sons/'+f)
