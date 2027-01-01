# Quels enregistrements sont la voix d'un petit ? Le stade « Juvenile » posé sur iNaturalist, ou les mots de l'auteur. Écrit donnees/cris.json.
import json,re,time,urllib.request as u
S=json.load(open('donnees/sons.json'));P={}
import glob
for f in glob.glob('donnees/fiches/[0-9]*.json'):
    for s in ((json.load(open(f)).get('sons') or {}).get('liste') or []):P[s['i']]=s
for l in S.values():
    for s in l:P[s['i']]=s
L=[s for s in P.values() if isinstance(s.get('o'),int) and ('/' in (s.get('t') or '/'))];O=sorted({s['o'] for s in L});J=set();print(len(P),len(L),len(O))
for k in range(0,len(O),200):
    for e in range(5):
        try:r=json.load(u.urlopen(u.Request('https://api.inaturalist.org/v1/observations?per_page=200&id='+','.join(map(str,O[k:k+200])),headers={'User-Agent':'Aelivenn/1.0'}),timeout=60))['results'];break
        except Exception:time.sleep(5*(e+1))
    for o in r:
        v={a['controlled_value_id'] for a in o['annotations'] if a['controlled_attribute_id']==1}
        if 8 in v and 2 not in v:J.add(o['id'])
    time.sleep(1)
W=re.compile(r'^\W*(young|juv\.?|juvenile?|juvenil|kit|baby|begging calls?,? juveniles?|juvenile calls?)\W*$|\b(bear cub|baby (kites?|hedgehog)|young begging|chicks! +demanding|jeune bouquetin|juv begging|richiamo verso i genitori)\b',re.I)
T={str(s['i']):['jeune','a'] for s in L if s['o'] in J or W.search(s.get('n') or '')}
json.dump(T,open('donnees/cris.json','w'),separators=(',',':'));print(len(J),len(T))
N={str(e[0]):e[2] for e in json.load(open('donnees/catalogue.json'))['e']}
for i,l in S.items():
    n=sum(str(s['i']) in T for s in l)
    if n and n==len(l):print('que des petits :',N.get(i) or i,n)
