"""Applique un contrôle à l'œil : python3 garde.py "n n n" (numéros refusés sur les planches lot*.png)."""
import json,sys
R='/home/claude/aelivenn.github.io/';F,L=json.load(open('lot.json'));non=[int(x) for x in sys.argv[1].split()]
bad={L[i][1] for i in non};ret=set(json.load(open(R+'donnees/photos-retirees.json')))|bad
D=json.load(open(R+'donnees/groupes.json'))['e'];K=json.load(open(R+'donnees/catalogue.json'));cat={r[0]:r for r in K['e']};li=set(json.load(open(R+'donnees/fiches/liste.json')));pv=json.load(open(R+'outils/portraits-verifies.json'));n=0
try:vu=set(json.load(open('vus.json')))
except Exception:vu=set()
for i,keep in F:
    vu.add(i)
    if str(i) not in D:continue
    f=f'{R}donnees/fiches/{i}.json';d=json.load(open(f));k=set(keep)-ret;d['photos']=[p for p in d['photos'] if p['i'] in k];d.pop('chaine',None);d.pop('choix',None)
    if not d['photos']:continue
    json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'));li.add(i);n+=1
    if str(i) not in pv or pv[str(i)][0] in ret:
        p=next((p for p in d['photos'] if p['c']=='portrait'),d['photos'][0])
        if p['k'] in K['k'] and (not cat[i][9] or cat[i][9][0] in ret):pv[str(i)]=[p['i'],p['e'],p['q'],K['k'].index(p['k'])]
json.dump(sorted(ret),open(R+'donnees/photos-retirees.json','w'));json.dump(sorted(li),open(R+'donnees/fiches/liste.json','w'));json.dump(pv,open(R+'outils/portraits-verifies.json','w'),ensure_ascii=False);json.dump(sorted(vu),open('vus.json','w'));print(n,'fiches ajoutées,',len(li),'au total')
