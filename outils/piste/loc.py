import numpy as np,json,re,sys
K=json.load(open('K.json'));s=open('/home/claude/aelivenn.github.io/app/piste.js').read();C={e[1]:e for e in json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'))['e']}
import subprocess
js=s[s.index('export const CL = ')+18:s.index('// La forme d')].strip().rstrip(';');cl=json.loads(subprocess.run(['node','-e','console.log(JSON.stringify('+js+'))'],capture_output=True,text=True).stdout)
def pri(k):
    t=cl[k];n=sum(C[l][6] for l in t[1] if l in C);return 1 if (len(t)>2 or k in('chat','insecte')) else 1 if n>20 else .85 if n>3 else .45 if n else .06
P=np.array([pri(k) for k in K]);print({k:float(p) for k,p in zip(K,P) if p<1})
G={}
for a,l in {'sabot':'chevreuil cerf sanglier isard mouton vache equide','patte':'renard chien blaireau loutre ours chat genette martre putois hermine raton ecureuil lievre lapin castor ragondin rat souris herisson marmotte','oiseau':'heron canard goeland faisan corbeau pigeon merle limicole poule-eau','autre':'lezard serpent crapaud tortue escargot insecte'}.items():
    for k in l.split():G[k]=a
def ev(f):
    d=np.load(f);S=d['S'];y=d['y'];J={x['i']:x for x in json.load(open('jeu.json'))};bo=np.array([J[i]['s']=='boue' for i in d['i']]);ok=P[y]>=.45
    S=S/ (2 if S.max()<=0 and S.min()<-20 else 1);p=np.exp(S-S.max(1,keepdims=True))*P;p/=p.sum(1,keepdims=True);o=p.argsort(1)[:,::-1]
    for n,m in(('tout',ok),('boue',ok&bo)):
        t1=o[m,0]==y[m];t3=(o[m,:3]==y[m][:,None]).any(1);c=p.max(1)[m];g=np.array([G[K[a]]==G[K[b]] for a,b in zip(o[m,0],y[m])]);print(f,n,m.sum(),'top1 %.3f top3 %.3f forme %.3f'%(t1.mean(),t3.mean(),g.mean()),[(s,round(float((c>=s).mean()),2),round(float(t1[c>=s].mean()),2)) for s in(.3,.5,.7)])
if __name__=='__main__':[ev(f) for f in sys.argv[1:]]
