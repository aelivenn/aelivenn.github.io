# Ajoute les poissons du Pays basque à donnees/monde.json, avec la photo choisie à l'œil (vivant, dans l'eau).
import json,re,urllib.request,urllib.parse,time,concurrent.futures as cf,os
os.chdir('/home/claude/aelivenn.github.io')
CH=[8,17,19,32,40,47,57,67,73,84,94,105,110,123,134,139,146,159,169,175,183,191,202,211,217,227,242,266]+[270+x for x in (3,11,20,30,48,60,67,80,88,96,104,115,121,131,149,170,174,187,192,201,217,229,241,249,268)]+[540+x for x in (1,12,24,29,43,46,55,64,74,83,92,107,112,123,129,143,149,154,167,173,181,191,201,209,218,232,237,250)]
R=[r for r in json.load(open('/home/claude/travail/poissons_ici.json'))];R2=[r for r in R if r['c']]
pick={}
for n in CH:
    r=R2[(n-1)//9];pick[r['i']]=r['c'][(n-1)%9]
G=json.load(open('donnees/groupes.json'));C=json.load(open('donnees/catalogue.json'));M=json.load(open('donnees/monde.json'));import sys;sys.path.insert(0,'outils')
s=open('outils/groupes.py').read();s=s.split("if __name__=='__main__'")[0];ns={'__name__':'x'};exec(compile(s,'g','exec'),ns);groupe=ns['groupe']
gi=C['g'].index('Actinopterygii');DOM={'Carassius auratus','Cyprinus rubrofuscus'};deja={r[0] for r in M['e']};FR={'Barbatula hispanica':0,'Parachondrostoma miegii':0};n=0;ici=[]
RK={'phylum':'p','class':'c','order':'o','family':'f'}
for r in R:
    if r['la'] in DOM or r['i'] in deja:continue
    an=[a for a in r['an'] if a[1] in RK]
    for a in an:
        if str(a[0]) not in C['a'] and str(a[0]) not in M['a']:M['a'][str(a[0])]=[RK[a[1]],a[2],a[3] or 0]
    c=pick.get(r['i']);M['e'].append([r['i'],r['la'],r['fr'] if r['fr'] and r['fr']!=r['la'] else 0,gi,[a[0] for a in an],r['obs'],groupe('Actinopterygii',r['la'],{a[2] for a in r['an']}),[c[0],c[1],c[2][:60],c[3]] if c else 0,0]);ici.append([r['i'],r['n']]);n+=1
M['e'].sort(key=lambda r:-r[5]);json.dump(M,open('donnees/monde.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(ici,open('/home/claude/travail/ici.json','w'));print(n,len(pick),[r['fr'] or r['la'] for r in R if r['i'] not in pick])
