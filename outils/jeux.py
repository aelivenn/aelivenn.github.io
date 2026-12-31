"""Rassemble les chants et les indices des fiches vérifiées pour les jeux. À relancer après chaque récolte."""
import json,glob,os
T={'empreinte':'une empreinte','plume':'une plume','crotte':'une crotte ou une pelote','construction':'un nid, un terrier ou un abri'};OK=set(json.load(open('donnees/indices-ok.json')));so=[];ind=[]
for f in sorted(glob.glob('donnees/fiches/[0-9]*.json')):
    d=json.load(open(f));L=(d.get('sons') or {}).get('liste') or []
    for s in [s for s in L if s.get('loc') and os.path.exists(s['loc'])][:2]:so.append([d['i'],s['loc'],s['q'],s['k']])
    n={}
    for p in d['photos']:
        if p['c'] in T and p['i'] in OK and n.get(p['c'],0)<4:n[p['c']]=n.get(p['c'],0)+1;ind.append([d['i'],T[p['c']],p['i'],p['e'],p['q'],p['k']])
K=json.load(open('donnees/catalogue.json'))['k'];N={'empreinte':'une empreinte','plume':'une plume','crotte':'une crotte','pelote':'une pelote','repas':'un reste de repas','nid':'un nid','oeuf':'des œufs','terrier':'un terrier ou un abri','galle':'une galle'};deja={x[2] for x in ind}
for i,l in json.load(open('donnees/traces.json')).items():
    ind+=[[int(i),N[p[0]],p[1],p[2],p[3],K[p[4]]] for p in l if p[0] in N and p[1] not in deja]
json.dump({'sons':so,'indices':ind},open('donnees/jeux.json','w'),ensure_ascii=False,separators=(',',':'));print(len(so),'sons',len(ind),'indices')
