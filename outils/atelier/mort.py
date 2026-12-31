# Apprend à reconnaître un animal mort ou une dépouille, pour n'en laisser passer aucun. Les exemples ne sont ni gardés ni montrés : seule leur empreinte chiffrée sert.
import json,sys,os,time,numpy as np,concurrent.futures as cf;sys.path.insert(0,'.')
from oeil import *
from remplace import api
def emb(L,out):
    if os.path.exists(out+'.npy'):return np.load(out+'.npy'),json.load(open(out+'.json'))
    E=[];K=[]
    with cf.ThreadPoolExecutor(16) as ex:
        for k in range(0,len(L),64):
            for p,i in zip(L[k:k+64],ex.map(im,L[k:k+64])):
                if isinstance(i,str):continue
                e=S.run(None,{nom:i[None].astype('f4')})[0].reshape(-1);E.append(e/np.linalg.norm(e));K.append(p)
            if k%1280==0:print(out,k,len(L),flush=True)
    E=np.array(E,'f4');np.save(out+'.npy',E);json.dump(K,open(out+'.json','w'));return E,K
def ex(v,n):
    R=[]
    for t in (3,40151,26036,20978):
        for pg in range(1,n+1):
            for o in api(dict(taxon_id=t,term_id=17,term_value_id=v,quality_grade='research',photo_license='cc0,cc-by,cc-by-sa,cc-by-nc,cc-by-nc-sa',per_page=150,page=pg,order_by='created_at' if v==19 else 'votes'))['results']:
                p=(o.get('photos') or [None])[0]
                if p and 'open-data' in p['url']:R.append([p['id'],o['taxon']['id'],'x',p['url'].split('.')[-1].split('?')[0]])
            time.sleep(1)
    return R
if __name__=='__main__':
    A,_=emb(ex(19,3),'mo');print('morts',len(A),flush=True);B,_=emb(ex(18,3),'vi');print('vivants',len(B),flush=True)
    G={'Aves','Mammalia','Reptilia','Amphibia'};C=json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'));W=json.load(open('/home/claude/aelivenn.github.io/donnees/monde.json'));V={r[0]:C['g'][r[3]] for r in C['e']+W['e']}
    P=[p for p in json.load(open('liens.json')) if V.get(p[1]) in G and p[2] in 'pmf'];print('à voir',len(P),flush=True);emb(P,'tous');print('fini')
