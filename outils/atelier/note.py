import json,sys,os,numpy as np
os.chdir('/home/claude/travail/clip');A=sys.argv;sys.argv=['x'];sys.path.insert(0,'.')
import c
def tx(L):
    E=[]
    for s in L:v=c.t.run(['text_embeds'],{c.t.get_inputs()[0].name:np.array([c.tok(s)],'i8')})[0][0];E.append(v/np.linalg.norm(v))
    return np.array(E)
BON=['a beautiful professional wildlife photo','a stunning sharp nature photograph','an award-winning macro photograph','a beautiful photo of a wild animal in its natural habitat','a beautiful photo of a flower with a soft background']
MAL={'ordure':['trash and garbage','a toilet','a plastic bucket','litter on the ground'],'batiment':['a brick wall','a chimney on a roof','a building','a window','a concrete floor','a car','a metal fence','a road with asphalt','a wooden plank of a house'],'main':['a hand holding an animal','a person holding a plant','human fingers'],'flou':['a blurry out of focus photo','a dark grainy photo','a low quality photo','an overexposed photo'],'petit':['a tiny animal far away in the distance','an empty landscape with nothing visible','a tangle of branches'],'labo':['a pinned insect specimen','a specimen on white paper','a museum display','a ruler next to a specimen','a petri dish','an aquarium tank','a cage','a plastic box','a trail camera infrared photo','a photo of a screen'],'mort':['a dead animal','roadkill','a carcass','bones']}
def charge():
    K=[];E=[]
    for p in(0,1):
        f=f'/home/claude/travail/beau/e{p}'
        if os.path.exists(f+'.json'):
            k=json.load(open(f+'.json'));e=np.load(f+'.npy').astype('f4');n=min(len(k),len(e));K+=k[:n];E.append(e[:n])
    return K,np.concatenate(E)
if __name__=='__main__':
    b=tx(BON);M=[(k,s) for k,l in MAL.items() for s in l];m=tx([s for _,s in M]);np.savez('/home/claude/travail/beau/t.npz',b=b,m=m);json.dump(M,open('/home/claude/travail/beau/t.json','w'))
    K,E=charge();B=E@b.T;Z=E@m.T;print(len(K),B.mean(0),Z.mean(0).round(3))
