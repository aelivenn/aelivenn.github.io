import json,os,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as T
e=json.load(open('/home/claude/aelivenn.github.io/donnees/traces.json'))['e'];L=[(p[0],p[1],p[2],int(i)) for i,l in e.items() for p in l if p[0]!='empreinte']
def f(x):
    d=f'im/{x[1]}.jpg'
    if os.path.exists(d):return 1
    for _ in range(3):
        try:open(d,'wb').write(u.urlopen(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{x[1]}/medium.{x[2]}',timeout=30).read());return 1
        except Exception:pass
    return 0
with T(16) as ex:r=list(ex.map(f,L))
L=[x for x,a in zip(L,r) if a];json.dump([{'i':x[1],'c':x[0],'e':x[3]} for x in L],open('genre.json','w'));json.dump([x[1] for x in L],open('genre-i.json','w'));print(len(L))
