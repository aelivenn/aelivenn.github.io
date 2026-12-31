import zipfile,json,sys,re,pickle
part=int(sys.argv[1]);C='cat/';NV=[r[1] for r in json.load(open('monde-e.json'))]+[r[1] for r in json.load(open('plus/listes.json')) if r[6]=='species'];T={**json.load(open(C+'pyrenees-atlantiques.json')),**json.load(open(C+'france.json'))};A=json.load(open(C+'ancetres.json'))
SP=set(NV)-{t['l'] for t in T.values()};GE={n.split()[0] for n in NV}
z=zipfile.ZipFile('frwiki.zip');F=sorted(i.filename for i in z.infolist() if i.filename.endswith('.jsonl') and 'MACOSX' not in i.filename);out=open(f'plus/wiki{part}.jsonl','w');n=0
def texte(p):
    t=p.get('type')
    if t=='paragraph': return p.get('value','')
    if t=='list': return '\n'.join('• '+x for x in(texte(q) for q in p.get('has_parts',[])) if x)
    if t=='list_item': return ' '.join([p.get('value','')]+[texte(q) for q in p.get('has_parts',[])]).strip()
    return ''
def sec(s,h=2):
    o=[]
    for p in s.get('has_parts',[]):
        if p.get('type')=='section': o+=sec(p,h+1)
        else:
            x=texte(p).strip()
            if x: o.append([h,s.get('name') or '',x])
    return o
RX=re.compile(r'\b([A-Z][a-zë]+ [a-zë]+(?:-[a-zë]+)?)\b')
for f in F[part::2]:
    for l in z.open(f):
        if b'axobox' not in l: continue
        d=json.loads(l);S=d.get('sections') or [];ti=d['name'];ab=' '.join(x[2] for s in S if s.get('name')=='Abstract' for x in sec(s))[:420]
        inf=[];
        def ch(p):
            for q in p.get('has_parts',[]) or []:
                if q.get('type')=='field' and q.get('name'): inf.append([q['name'],q.get('value','')])
                else: ch(q)
            if p.get('type')=='section' and p.get('name'): inf.insert(0,['_',p['name']])
        for b in d.get('infoboxes') or []: ch(b)
        c=[];
        if ti in SP: c.append((3,ti))
        for k,v in inf:
            if 'inomi' in k or k=='_':
                for m in RX.findall(v):
                    if m in SP: c.append((2 if k!='_' else 2.5,m))
        if not re.search(r'\b(est un|est le|est la|un) (sous-)?(genre|famille|ordre)\b',ab[:300]):
            for m in RX.findall(ab)[:3]:
                if m in SP: c.append((1.5,m))
        if not c and ti in GE: c=[(3,ti)]
        elif not c:
            for k,v in inf:
                if k=='_' and v in GE: c=[(2,v)]
        if not c: continue
        co={};
        for s,m in c: co[m]=max(co.get(m,0),s)
        out.write(json.dumps(dict(t=ti,u=d.get('url'),d=d.get('date_modified'),c=co,i=[x for x in inf if x[0]!='_'],s=[x for s in S for x in sec(s)]),ensure_ascii=False)+'\n');n+=1
    print(f,n,flush=True)
print('FINI',n)
