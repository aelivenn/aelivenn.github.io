import json,os,re
os.chdir('/home/claude/aelivenn.github.io')
CH={0:'2 4 1 4 2 1 1 3 6 6 5 2 4 5 6 2 4 6 3 4 3 5 2 4 3 5 4 6 4 4 3 5 3 1 4 5',1:'1 3 5 6 1 5 1 3 1 6 3 6 5 2 3 3 1 3 4 1 4 2 5 4 1 6 4 4 1 4 1 3 4 1 4 5',2:'6 2 6 1 5 5 3 2 3 1 1 2 3 4 5 5 6 2 1 5 3 4 1 1 3 5 2 1 3 1 4 1 1 3 1 2',3:'4 1 1 2 5 2 5 4 2 4 5 3 5 6 4 4 6 6 2 3 1 6 6 3 4 2 4 1 1 6 5 4 3 3 5 2',4:'4 2 3 3 1 2 1 1 6 6 2 3 5 1 4 3 3 3 3 2 2 2 4 5 5 5 2 3 4 3 3 1 3 3 1 5',5:'3 6 6 1 2 1 1 2 5 5 1 4 4 3 3 3 3 2 4 1 2 5 4 1 4 3 4 2 5 4 2 2 3 2 3 1',6:'4 1 2 4 4 3 1 3 3 3 2 1 5 5 1 4 6 4 3 3 4 5 3 4 1 5'}
K=[int(x) for i in range(7) for x in CH[i].split()];R=json.load(open('/home/claude/travail/coraux.json'));assert len(K)==len(R)==242,(len(K),len(R))
C=json.load(open('donnees/catalogue.json'));M=json.load(open('donnees/monde.json'));G=json.load(open('donnees/groupes.json'));gi=C['g'].index('Animalia');gr=[g[1] for g in G['g']].index('coraux');deja={r[0] for r in M['e']+C['e']};RK={'phylum':'p','class':'c','order':'o','family':'f'};T={'Actiniaria':'a','Scleractinia':'d','Octocorallia':'g','Corallimorpharia':'j','Zoantharia':'j','Ceriantharia':'t','Antipatharia':'n'};E=json.load(open('donnees/eau.json'));E['a']={};n=0
for r,k in zip(R,K):
    an=[a for a in r['an'] if a[1] in RK];E['a'][str(r['i'])]=[T[r['o']],r.get('ici',0),r.get('fr',0)]
    c=r['c'][k-1];ph=[c[0],c[1],c[2][:60],c[3]]
    if r['i'] in deja:
        for e in M['e']:
            if e[0]==r['i']:e[7]=ph
        continue
    for a in an:
        if str(a[0]) not in C['a'] and str(a[0]) not in M['a']:M['a'][str(a[0])]=[RK[a[1]],a[2],a[3] or 0]
    M['e'].append([r['i'],r['la'],r['nfr'] if r['nfr'] and r['nfr']!=r['la'] else 0,gi,[a[0] for a in an],r['obs'],gr,ph,0]);n+=1
M['e'].sort(key=lambda r:-r[5]);json.dump(M,open('donnees/monde.json','w'),ensure_ascii=False,separators=(',',':'));E['c']=E['c'][:2]+[f"{next(e for e in M['e'] if e[1]=='Parazoanthus axinellae')[7][0]}/medium.{next(e for e in M['e'] if e[1]=='Parazoanthus axinellae')[7][1]}"];json.dump(E,open('donnees/eau.json','w'),ensure_ascii=False,separators=(',',':'));print(n,len(M['e']),E['c'])
