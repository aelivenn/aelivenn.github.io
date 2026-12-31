import json,re,numpy as np,sys
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
CL=['chant','appel','alarme','petit','tambour']
OTE=re.compile(r"song ?(thrush|sparrow|birds?|meter)\w*|songbirds?|car alarm|fire alarm|https?://\S+|bird ?song",re.I)
N={'alarme':r"\b(alarm(?:ing|ed)?(?: ?calls?| ?calling)?|alarmrufe?|cris? d.alarme|scold\w*|mobbing)\b",'petit':r"\b(begging|fledglings?|nestlings?|quémand\w*|juveniles? call\w*|chicks? call\w*|bettel\w*)\b",'tambour':r"\b(drumming|drums?|tambour\w*|trommel\w*)\b",'chant':r"\b(songs?|singing|sang|sings|chant(?:e|eur|ant|s)?|gesang|singend\w*|canto|cantando|subsong|zang)\b",'appel':r"\b(calls?|calling|cris?|rufe?|reclamo|roep)\b"}
N={k:re.compile(v,re.I) for k,v in N.items()};DOUTE=re.compile(r"\?|\b(not|no|maybe|perhaps|possib\w*|probabl\w*|unsure|wonder\w*|think|sounds? like|like an?|also|other|and|with|then|plus|followed|background|end|or|et|puis|und|dann|y)\b|&|\+|;",re.I)
def etiq(d,strict=False):
    d=OTE.sub(' ',d or '');h=[k for k in N if N[k].search(d)]
    if strict and (len(d)>70 or DOUTE.search(d)):return None
    if 'alarme' in h and not {'chant','petit','tambour'}&set(h):return 'alarme'
    if 'petit' in h and not {'chant','alarme','tambour'}&set(h):return 'petit'
    if h==['tambour']:return 'tambour'
    if h==['chant']:return 'chant'
    if h==['appel']:return 'appel'
if __name__=='__main__':
    E=np.load('cris/e.npy');K=json.load(open('cris/k.json'));E=E/np.linalg.norm(E,axis=1,keepdims=True);y=np.array([CL.index(etiq(k[6])) if etiq(k[6]) else -1 for k in K]);s=np.array([etiq(k[6],True) is not None for k in K]);g=np.array([k[3] for k in K]);sp=np.array([k[1] for k in K]);m=y>=0
    E,y,s,g,sp=E[m],y[m],s[m],g[m],sp[m];print('sons',len(y),'nets',s.sum(),[(c,int((y==i).sum()),int((s&(y==i)).sum())) for i,c in enumerate(CL)])
    w=np.where(s,1,.4);
    for nom,G in(('observateur',g),('espèce',sp)):
      for C in (30,100,300):
        P=np.zeros((len(y),5))
        for a,b in GroupKFold(6).split(E,y,G):
            P[b]=LogisticRegression(C=C,max_iter=600,class_weight='balanced').fit(E[a],y[a],sample_weight=w[a]).predict_proba(E[b])
        q=P.argmax(1);c=P.max(1);print(nom,C,'juste nets %.3f'%(q[s]==y[s]).mean())
        if C==100:
            for t in(.5,.6,.7,.8,.9):
                z=s&(c>=t);print('  seuil',t,'couvre %.2f'%(z.sum()/s.sum()),'juste %.3f'%(q[z]==y[z]).mean(),' '.join(f'{CL[k]} {int((z&(q==k)).sum())}:{(y[z&(q==k)]==k).mean():.2f}' for k in range(5) if (z&(q==k)).any()))
            M=np.zeros((5,5),int);np.add.at(M,(y[s],q[s]),1);print(M)
