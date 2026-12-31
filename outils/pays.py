"""donnees/pays.json : contours des pays (Natural Earth 1:50m, domaine public, via world-atlas) simplifiés, avec leur nom français au milieu."""
import json,sys,math
T=json.load(open(sys.argv[1]));C=json.load(open(sys.argv[2]));FR=json.load(open(sys.argv[3]))['countries'];num={str(int(x[2])):x[0] for x in C}
s,t=T['transform']['scale'],T['transform']['translate'];A=[]
for a in T['arcs']:
    x=y=0;o=[]
    for p in a:x+=p[0];y+=p[1];o.append((x*s[0]+t[0],y*s[1]+t[1]))
    A.append(o)
def dp(P,e):
    if len(P)<3:return P
    a,b=P[0],P[-1];m,k=0,0;dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy)
    for i in range(1,len(P)-1):
        d=abs(dy*(P[i][0]-a[0])-dx*(P[i][1]-a[1]))/L if L else math.hypot(P[i][0]-a[0],P[i][1]-a[1])
        if d>m:m,k=d,i
    return dp(P[:k+1],e)[:-1]+dp(P[k:],e) if m>e else [a,b]
sys.setrecursionlimit(9999);A=[dp(a,.045) for a in A]
def ring(r):
    o=[]
    for i in r:
        a=A[i] if i>=0 else A[~i][::-1];o+=a if not o else a[1:]
    return o
def aire(r):return abs(sum(r[i][0]*r[i-1][1]-r[i-1][0]*r[i][1] for i in range(len(r)))/2)
O=[];N=[]
for g in T['objects']['countries']['geometries']:
    if g['type'] is None:continue
    P=[g['arcs']] if g['type']=='Polygon' else g['arcs'];R=[]
    for p in P:
        for r in p[:1]:
            q=ring(r)
            if aire(q)>.03 and len(q)>3:R.append(q)
    if not R:continue
    O.append([[round(c*20) for p in r for c in p] for r in R]);m=max(R,key=aire);a2=num.get(str(int(g.get('id') or 0)));n=FR.get(a2);n=n[0] if isinstance(n,list) else n
    if n and g['properties']['name']!='Antarctica':
        S=aire(m);cx=sum((m[i][0]+m[i-1][0])*(m[i][0]*m[i-1][1]-m[i-1][0]*m[i][1]) for i in range(len(m)));cy=sum((m[i][1]+m[i-1][1])*(m[i][0]*m[i-1][1]-m[i-1][0]*m[i][1]) for i in range(len(m)));z=sum(m[i][0]*m[i-1][1]-m[i-1][0]*m[i][1] for i in range(len(m)));N.append([{'États-Unis d\'Amérique':'États-Unis','Russie, Fédération de':'Russie',"Royaume-Uni de Grande-Bretagne et d'Irlande du Nord":'Royaume-Uni'}.get(n,n),round(cx/3/z,1),round(cy/3/z,1),round(S)])
N.sort(key=lambda x:-x[3]);json.dump({'p':O,'n':N},open('donnees/pays.json','w'),ensure_ascii=False,separators=(',',':'));print(len(O),len(N),[x[0] for x in N[:60]])
