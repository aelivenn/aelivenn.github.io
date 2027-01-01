src=open('tri.py').read();a,b=src.split("O=json.load(open('obs.json'))")
exec(a)
n,k=int(sys.argv[1]),int(sys.argv[2]);e=Oeil('clip',1);deja={x['i'] for x in json.load(open('jeu.json'))+json.load(open('jeu2.json'))};fait={};t0=time.time()
while 1:
    fin=os.path.exists('tire2.fini');O=json.load(open('obs2.json'));L=[(o['c'],o['t'],o['o'],o['u'],o['eu'],*p) for o in O for p in o['p'] if p[0]%k==n and p[0] not in fait]
    for x in L:
        f=f'im/{x[5]}.jpg'
        if not os.path.exists(f):continue
        fait[x[5]]=None
        if x[5] in deja:continue
        try:v=e(vues(f,224,e.ms,(1,))[0])
        except Exception:continue
        v=v/np.linalg.norm(v);s=np.exp(100*(E@v));s/=s.sum();g={}
        for (q,_),p in zip(Q,s):g[q]=round(g.get(q,0)+float(p),3)
        fait[x[5]]=[*x,g]
    json.dump([x for x in fait.values() if x],open(f'tr2-{n}.json','w'));print(len(fait),round(time.time()-t0),flush=True)
    if fin:break
    time.sleep(10)
open(f'tr2-{n}.fini','w').write('')
