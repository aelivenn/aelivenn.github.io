# Pose dans le catalogue et le monde les nombres et les mois de GBIF (depuis 2010). r[5] France, r[6] département sans répétition, r[7]/r[8] mois : bits 0-11 mois bien notés, bits 12-23 mois où il y en a peu, r[13] chauves-souris : nombre de départements
import json,os,sys
A='/home/claude/aelivenn.github.io/donnees/';T='/home/claude/travail/compte/';j=lambda f:json.load(open(T+f)) if os.path.exists(T+f) else {}
C=json.load(open(A+'catalogue.json'));S=j('sur.json');D=j('m-64.json');F=j('m-fr.json');U=json.load(open(A+'uniques.json'));SE=j('seuls.json');CH=j('chauves.json');W=j('mondial.json');B=j('bats.json');AU=j('autres.json')
reste=sum(1 for k,v in D.items() if k not in CH and k not in U and 1<v[0]<=900 and k not in SE)
for k,n in U.items():
    if k in D and k not in CH:D[k][0]=n
D.update(SE);D.update(CH)
def masque(l):
    m=max(l[1:]);b=0
    for i,n in enumerate(l[1:]):
        if n and n>=m*.08:b|=1<<i
        elif n:b|=1<<(i+12)
    return b
ch=0;sans=0;vide=[];KN=j('cles.json');RE=json.load(open(A+'cles-reunies.json'));com=0
for r in C['e']:
    k=S.get(str(r[0]))
    if not k and str(r[0]) in AU:k=AU[str(r[0])][0]
    if not k:sans+=1;continue   # inconnue de GBIF : le compte d'iNaturalist reste
    if str(r[0]) in RE and (KN[str(r[0])][2] or '')!=r[1] and any((KN[i2][2] or '')==n2 for i2,n2 in [(str(x[0]),x[1]) for x in C['e'] if x[1] in RE[str(r[0])]]):com+=1;continue   # GBIF la range sous une autre de nos espèces : elle garde son propre compte, celui d'iNaturalist
    k=str(k);a=r[5:9];d=D.get(k);f=F.get(k) or W.get('f:'+k)
    for k2 in AU.get(str(r[0]),[]):
        k2=str(k2)
        if k2==k:continue
        som=lambda a,b:[x+y for x,y in zip(a,b)] if a and b else a or b
        d=som(d,D.get(k2));f=som(f,F.get(k2))
    if f and f[0]:r[5]=f[0];r[8]=masque(f)
    else:vide.append(r[1]);continue   # GBIF n'a rien : le compte d'iNaturalist reste
    r[6]=d[0] if d else 0;r[7]=masque(d) if d else 0;r[5]=max(r[5],r[6]);t=(r[7]|r[7]>>12)&4095&~((r[8]|r[8]>>12)&4095);r[8]|=t<<12;ch+=a!=r[5:9]
    del r[13:]
    if k in B:
        while len(r)<13:r.append(0 if len(r)==12 else None)
        r.append(B[k])
for r in C['e']:
    r[5]=max(r[5],r[6]);t=(r[7]|r[7]>>12)&4095&~((r[8]|r[8]>>12)&4095);r[8]|=t<<12
C['e']=[r for r in C['e'] if r[1].split()[0]!='Equus'];print('comptées à part',com);C['jour']='2027-01-02';json.dump(C,open(A+'catalogue.json','w'),ensure_ascii=False,separators=(',',':'))
print('changés',ch,'inconnues',sans,'France zéro',len(vide),vide[:10],'pas encore dédoublées',reste)
if sum(1 for k in W if k[0]=='m')<23000:sys.exit('monde : compte pas fini, on ne mélange pas')
M=json.load(open(A+'monde.json'));n=0
for r in M['e']:
    k=S.get(str(r[0]));w=W.get(f'm:{k}') if k else None
    if w and w[0]:
        r[5]=w[0];del r[9:];r+=[masque(w),(F.get(str(k)) or [0])[0]];n+=1
json.dump(M,open(A+'monde.json','w'),ensure_ascii=False,separators=(',',':'));print('monde',n,len(M['e']))
