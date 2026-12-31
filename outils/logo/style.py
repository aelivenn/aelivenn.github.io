# Un seul style pour tout le dessin : aquarelle claire, puis crayon de couleur dont les traits suivent les formes (plumes, poils, branches).
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
N=2048;a=cv2.resize(cv2.imread('brut.png'),(N,N),interpolation=cv2.INTER_AREA).astype('f4')/255;rs=np.random.RandomState(2)
def kuwahara(x,r):
    g=x.mean(2);k=r+1;M=[];V=[]
    for dx in(-1,1):
        for dy in(-1,1):
            an=(k-1 if dx<0 else 0,k-1 if dy<0 else 0);m=cv2.boxFilter(x,-1,(k,k),anchor=an);v=cv2.boxFilter(g*g,-1,(k,k),anchor=an)-cv2.boxFilter(g,-1,(k,k),anchor=an)**2;M.append(m);V.append(v)
    w=1/(np.stack(V)+2e-5)**1.6;w/=w.sum(0);return (np.stack(M)*w[...,None]).sum(0)
obj=cv2.GaussianBlur(np.asarray(Image.open('objets.png').convert('L').resize((N,N)),'f4')/255,(0,0),1.2);fauve=cv2.GaussianBlur(np.asarray(Image.open('fins.png').convert('L').resize((N,N)),'f4')/255,(0,0),2)[...,None]
K1=cv2.GaussianBlur(kuwahara(a,2),(0,0),.9);K2=cv2.bilateralFilter(a,9,.10,4);p=K1*.55+K2*.45;p=p*(1-fauve)+(K2*.75+K1*.25)*fauve
lab=cv2.cvtColor(p,cv2.COLOR_BGR2LAB);L=lab[...,0]/100
# valeurs simplifiées et éclaircies, comme un lavis en quelques couches
n=8;q=L*n;f=q-np.floor(q);L2=(np.floor(q)+1/(1+np.exp(-(f-.5)*9)))/n;L=L*.68+L2*.32;L=.09+.91*L**.84;lab[...,0]=L*100;lab[...,1:]*=1.10;p=np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2BGR),0,1)
# direction des formes
g=cv2.GaussianBlur(a.mean(2),(0,0),1.3);gx=cv2.Sobel(g,cv2.CV_32F,1,0);gy=cv2.Sobel(g,cv2.CV_32F,0,1);S=lambda z:cv2.GaussianBlur(z,(0,0),3.5);A,B,C=S(gx*gx),S(gy*gy),S(gx*gy);t=.5*np.arctan2(2*C,A-B)+np.pi/2;co=np.sqrt((A-B)**2+4*C*C);c=np.clip(co/(np.percentile(co,82)+1e-9),0,1)
u=np.cos(t);v=np.sin(t);s=np.sign(u*.8+v*-.6);s[s==0]=1;u*=s;v*=s;u=u*c+.80*(1-c);v=v*c-.60*(1-c);m=np.hypot(u,v)+1e-6;u=(u/m).astype('f4');v=(v/m).astype('f4')
yy,xx=np.mgrid[0:N,0:N].astype('f4')
def traits(gr,lon,sd):
    b=cv2.resize(rs.rand(int(N/gr),int(N/gr)).astype('f4'),(N,N),interpolation=cv2.INTER_CUBIC);o=b.copy()
    for d in(1,-1):
        X,Y=xx.copy(),yy.copy()
        for k in range(lon):
            uu=cv2.remap(u,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);vv=cv2.remap(v,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);X=X+d*uu;Y=Y+d*vv;o+=cv2.remap(b,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    o=(o-o.mean())/o.std();return np.clip(.5+o*sd,0,1)
fin=traits(1.25,11,.27);gros=traits(2.3,20,.25);h=.7*fin+.3*gros
Lm=p.mean(2);ton=np.clip(1.12-Lm,0,1);sat=p.max(2)-p.min(2)
# crayon : la même couleur, plus soutenue, posée en hachures ; le papier reste visible entre les traits
fonce=np.clip(p*.62-.02,0,1);clair=np.clip(p*1.06+.05,0,1);w=np.clip((h-.42)/.34,0,1);fond=cv2.GaussianBlur((cv2.imread('masque.png',0).astype('f4')/255) if 0 else np.asarray(Image.open('objets.png').convert('L').resize((N,N)),'f4')/255,(0,0),1.2);force=np.clip(.15+.5*ton+.18*sat,0,.55)*(.10+.90*fond)*(1-.25*fauve[...,0])
o=p*(1-force[...,None]*.9)+(clair*(1-w[...,None])+fonce*w[...,None])*force[...,None]*.9
# contours au crayon brun, fins et irréguliers
gs=cv2.GaussianBlur(p.mean(2),(0,0),1.1)-.99*cv2.GaussianBlur(p.mean(2),(0,0),2.4);e=np.clip((-gs-.004)/.05,0,1)*(.4+.8*fin)*(.25+.75*fond);e=np.clip(e,0,1)[...,None]*.6;o=o*(1-e)+np.array([.16,.20,.27])*e
# papier : le même grain partout
gp=cv2.GaussianBlur(rs.rand(N,N).astype('f4'),(0,0),.8);gp=(gp-gp.mean())/gp.std();o=np.clip(o*(1+.016*gp[...,None]),0,1)
F=Image.fromarray((o[...,::-1]*255).astype('u1'));F.save('planche.png')
SER=F.crop((int(N*.065),int(N*.05),int(N*.965),int(N*.95)))
for nn,wd,I in(('icone-512',512,SER),('icone-masque',512,F),('icone-192',192,SER)):I.resize((wd,wd),Image.LANCZOS).save(nn+'.png',optimize=True)
W=Image.new('RGB',(1300,900),(222,222,222));W.paste(F.resize((860,860),Image.LANCZOS),(20,20));x=900
for wd in(192,96,48):
    k=Image.new('L',(wd*4,wd*4),0);ImageDraw.Draw(k).ellipse((0,0,wd*4,wd*4),fill=255);W.paste(F.crop((int(N*.08),int(N*.08),int(N*.92),int(N*.92))).resize((wd,wd),Image.LANCZOS),(x,340),k.resize((wd,wd)));x+=wd+14
W.save('vue.png');F.crop((950,900,1850,1750)).save('zoom.png')
