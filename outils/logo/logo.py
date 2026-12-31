# Logo façon planche de naturaliste : aquarelle et crayon sur papier, d'après de vraies photos libres (crédits dans la page Sources).
import numpy as np,cv2,random,math
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
Z=2048;rs=np.random.RandomState(4);random.seed(4)
def bruit(e,s=Z):return cv2.resize(rs.rand(s//e+2,s//e+2).astype('f4'),(s,s),interpolation=cv2.INTER_CUBIC)
def ouvre(f):return Image.open(f'vrai/{f}.png').convert('RGBA')
def net(im,g=70,h=200):
    a=np.asarray(im).copy();m=np.clip((a[...,3].astype('f4')-g)/(h-g),0,1);a[...,3]=(m*255).astype('u1');return Image.fromarray(a)
def taille(im,h=None,w=None):
    k=h/im.height if h else w/im.width;return im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS)
def dessine(im,clair=.75,crayon=.55,sat=1.15,flou=26):
    a=np.asarray(im);al=a[...,3:].astype('f4')/255;rgb=a[...,:3][...,::-1].copy();fond=np.full_like(rgb,250);rgb=(rgb*al+fond*(1-al)).astype('u1')
    p=cv2.edgePreservingFilter(rgb,flags=1,sigma_s=flou,sigma_r=.32);p=cv2.addWeighted(p,.78,cv2.bilateralFilter(rgb,9,40,9),.22,0).astype('f4')/255
    p=p**clair;g=cv2.cvtColor(rgb,cv2.COLOR_BGR2GRAY).astype('f4');k=max(3,int(max(im.size)/70)|1);sk=np.clip(g/(cv2.GaussianBlur(g,(k,k),0)+4),0,1);sk=np.clip((sk-.72)/.28,0,1)
    hs=cv2.cvtColor((np.clip(p,0,1)*255).astype('u1'),cv2.COLOR_BGR2HSV).astype('f4');hs[...,1]=np.clip(hs[...,1]*sat,0,255);p=cv2.cvtColor(hs.astype('u1'),cv2.COLOR_HSV2BGR).astype('f4')/255
    H,W=g.shape;gr=cv2.resize(bruit(3,max(H,W,64)),(max(H,W),max(H,W)))[:H,:W];pig=cv2.resize(bruit(60,max(H,W,64)),(max(H,W),max(H,W)))[:H,:W]
    p=p*(1-crayon*(1-sk))[...,None]*(1+.10*(gr-.5))[...,None]*(1+.12*(pig-.5))[...,None]
    e=cv2.morphologyEx((al[...,0]*255).astype('u1'),cv2.MORPH_GRADIENT,np.ones((3,3)))/255.;p=p*(1-.45*e)[...,None]
    o=np.dstack([np.clip(p[...,::-1],0,1)*255,al[...,0]*255]).astype('u1');return Image.fromarray(o)
papier=np.array([251,248,240],'f4')*np.ones((Z,Z,1),'f4');papier*=(1+.022*(bruit(2)-.5)+.02*(bruit(90)-.5))[...,None];F=Image.fromarray(np.clip(papier,0,255).astype('u1')).convert('RGBA')
def lavis(c,masq,op):
    # lavis d'aquarelle : bords irréguliers, plus foncés, pigments qui bougent
    m=masq.astype('f4')/255;n=bruit(40)*.6+bruit(14)*.4;m=np.clip((cv2.GaussianBlur(m,(0,0),16)+(n-.5)*.34-.36)/.12,0,1);b=np.clip(m-cv2.GaussianBlur(m,(0,0),9),0,1);t=op*m*(.72+.5*(bruit(120)-.5)+.18*(bruit(5)-.5))+.35*op*b
    f=np.asarray(F).astype('f4');q=np.array(c,'f4');f[...,:3]=f[...,:3]*(1-t[...,None])+f[...,:3]*q/255*t[...,None];return Image.fromarray(np.clip(f,0,255).astype('u1'))
def forme(fn):
    m=Image.new('L',(Z,Z),0);fn(ImageDraw.Draw(m));return np.asarray(m)
S=2
# soleil et lumière
F=lavis((255,214,120),forme(lambda d:d.ellipse((235*S,370*S,415*S,550*S),fill=255)),.95);F=lavis((255,232,190),forme(lambda d:d.ellipse((150*S,300*S,560*S,640*S),fill=255)),.35)
F=lavis((176,205,214),forme(lambda d:[d.ellipse((330*S,150*S,820*S,420*S),fill=255),d.ellipse((560*S,250*S,860*S,480*S),fill=255)]),.42)
# collines au loin et sol
F=lavis((150,184,176),forme(lambda d:d.polygon([(165*S,690*S),(235*S,640*S),(320*S,612*S),(430*S,632*S),(560*S,602*S),(660*S,586*S),(745*S,606*S),(820*S,646*S),(862*S,692*S),(850*S,720*S),(175*S,720*S)],fill=255)),.55)
F=lavis((142,170,98),forme(lambda d:d.ellipse((150*S,655*S,876*S,905*S),fill=255)),.8);F=lavis((96,134,72),forme(lambda d:d.ellipse((215*S,735*S,810*S,890*S),fill=255)),.55)
# étang : on rend d'abord le blanc du papier
m_=np.clip(cv2.GaussianBlur(forme(lambda d:d.ellipse((374*S,726*S,714*S,842*S),fill=255)).astype('f4')/255,(0,0),6),0,1)[...,None];f=np.asarray(F).astype('f4');f[...,:3]=f[...,:3]*(1-m_)+papier*m_;F=Image.fromarray(np.clip(f,0,255).astype('u1'))
F=lavis((132,190,208),forme(lambda d:d.ellipse((376*S,728*S,712*S,840*S),fill=255)),.98);F=lavis((96,158,182),forme(lambda d:d.ellipse((410*S,786*S,684*S,836*S),fill=255)),.5)
def pose(im,cx,bas,ang=0,op=1):
    global F
    if ang:im=im.rotate(ang,Image.BICUBIC,expand=True)
    L=Image.new('RGBA',(Z,Z),(0,0,0,0));L.paste(im,(round(cx*S-im.width/2),round(bas*S-im.height)),im)
    a=np.asarray(L).astype('f4');f=np.asarray(F).astype('f4');t=a[...,3:]/255*op;f[...,:3]=f[...,:3]*(1-t)+a[...,:3]*t*(.93+.07*f[...,:3]/250);F=Image.fromarray(np.clip(f,0,255).astype('u1'))
# sapin : détouré par la clarté du ciel
import json,io,requests
from PIL import ImageOps
try:T=Image.open('vrai/sapin_brut.png').convert('RGB')
except Exception:
    x=json.load(open('vrai/c.json'))['sapin2'][1];T=ImageOps.exif_transpose(Image.open(io.BytesIO(requests.get(f'https://inaturalist-open-data.s3.amazonaws.com/photos/{x[0]}/original.{x[1]}',timeout=90).content))).convert('RGB');T.save('vrai/sapin_brut.png')
a=np.asarray(T).astype('f4');g=a.max(2);m=np.clip((170-g)/45,0,1);a2=a/255;v=a2.mean(2,keepdims=True);vert=np.array([.36,.56,.34])*(.30+1.9*v)+a2*.35;T=Image.fromarray(np.dstack([np.clip(vert,0,1)*255,m*255]).astype('u1'),'RGBA');T.save('vrai/sapin_net.png')

A=np.asarray(T).astype('f4');Hh,Ww=A.shape[:2];yy,xx=np.mgrid[0:Hh,0:Ww].astype('f4');yy/=Hh;xx/=Ww
A[...,3]*=np.clip((.955-yy)/.03,0,1);A[...,3][(xx<.10)&(yy>.915)]=0
tr=np.clip(1-np.abs(xx-(.515+.006*np.sin(yy*9)))/(.012+.02*yy),0,1)*np.clip((yy-.25)/.2,0,1);lum=A[...,:3].mean(2,keepdims=True)/255;brun=np.array([148,108,76],'f4')*(.45+1.5*lum);tr=(tr>.25)[...,None]*.75;A[...,:3]=A[...,:3]*(1-tr)+brun*tr
T=Image.fromarray(np.clip(A,0,255).astype('u1'),'RGBA');T=T.crop(T.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox())
sap=dessine(taille(T,h=600*S),clair=.86,crayon=.35,sat=.92,flou=8)
# reflet dans l'étang, puis l'arbre
r=sap.transpose(Image.FLIP_TOP_BOTTOM).resize((sap.width,int(sap.height*.2))).filter(ImageFilter.GaussianBlur(9));q=np.asarray(r).copy();L=Image.new('RGBA',(Z,Z),(0,0,0,0));L.paste(r,(round(470*S-r.width/2),742*S));q=np.asarray(L).copy().astype('f4');q[...,3]*=forme(lambda d:d.ellipse((380*S,732*S,708*S,836*S),fill=255))/255*.5;f=np.asarray(F).astype('f4');t=q[...,3:]/255;f[...,:3]=f[...,:3]*(1-t)+q[...,:3]*t;F=Image.fromarray(np.clip(f,0,255).astype('u1'))
pose(sap,456,752)
D=ImageDraw.Draw(F)
def trait(pts,c,w,a=255):
    global F
    L=Image.new('RGBA',(Z,Z),(0,0,0,0));ImageDraw.Draw(L).line(pts,fill=c+(a,),width=w,joint='curve');F=Image.alpha_composite(F.convert('RGBA'),L)
def herbes(n,zone,cs,lo,hi,sauf=None):
    global F
    L=Image.new('RGBA',(Z,Z),(0,0,0,0));d=ImageDraw.Draw(L)
    for k in range(n):
        x=random.uniform(zone[0],zone[2]);y=random.uniform(zone[1],zone[3])
        if sauf and sauf(x,y):continue
        h=random.uniform(lo,hi);b=random.uniform(-.55,.55)*h;pts=[((x+b*u*u)*S,(y-h*u)*S) for u in(0,.25,.5,.75,1)];c=random.choice(cs)
        for i in range(4):d.line([pts[i],pts[i+1]],fill=c+(random.randint(150,235),),width=max(1,round((3.2-i*.7))))
    F=Image.alpha_composite(F.convert('RGBA'),L)
V1=[(74,112,58),(98,136,70),(128,158,84),(60,92,52),(158,176,96)]
sol=lambda x,y:((x-513)/360)**2+((y-778)/118)**2>1 or ((x-544)/174)**2+((y-785)/60)**2<1
herbes(1500,(160,690,870,890),V1,10,24,sol)
# rides et bord de l'étang
L=Image.new('RGBA',(Z,Z),(0,0,0,0));d=ImageDraw.Draw(L)
for k in range(90):
    a=random.uniform(0,6.28);u=random.uniform(0,.93)**.5;x=544+math.cos(a)*160*u;y=785+math.sin(a)*54*u;w=random.uniform(8,34);d.line([((x-w/2)*S,y*S),((x+w/2)*S,(y+random.uniform(-.6,.6))*S)],fill=random.choice([(246,250,248),(70,120,138),(210,230,232)])+(random.randint(90,190),),width=random.choice([1,2,2]))
for rr in(20,36,54):d.ellipse(((576-rr)*S,(780-rr*.26)*S,(576+rr)*S,(780+rr*.26)*S),outline=(250,252,250,210-rr*2),width=2)
F=Image.alpha_composite(F.convert('RGBA'),L)
for k in range(260):
    a=random.uniform(0,6.28);x=544+math.cos(a)*171;y=785+math.sin(a)*59;herbes(1,(x-3,y-2,x+3,y+3),V1,8,20)
# truite sauvage qui saute, libre
fi=net(ouvre('truite33'),70,190);p=np.asarray(fi).copy();h,w=p.shape[:2];Y,X=np.mgrid[0:h,0:w];X=X/w;Y=Y/h;p[...,3][(X>.715)]=0;p[...,3][(X>.70)&(Y>.64)]=0;fi=Image.fromarray(p);fi=fi.crop(fi.getchannel('A').point(lambda v:255 if v>60 else 0).getbbox());fi=dessine(taille(fi,h=112*S),clair=.62,crayon=.5,sat=1.35,flou=8);pose(fi,566,764)
L=Image.new('RGBA',(Z,Z),(0,0,0,0));d=ImageDraw.Draw(L)
for k in range(130):
    a=random.uniform(-2.9,-.25);u=abs(random.gauss(0,20));x=576+math.cos(a)*u*1.5;y=779+math.sin(a)*u*.95;q=random.uniform(.5,1.9);d.ellipse(((x-q)*S,(y-q)*S,(x+q)*S,(y+q)*S),fill=(255,255,255,random.randint(150,240)))
for k in range(26):
    a=random.uniform(-2.7,-.45);u=random.uniform(12,34);d.line([((576+math.cos(a)*4)*S,780*S),((576+math.cos(a)*u)*S,(780+math.sin(a)*u*.8)*S)],fill=(250,253,254,170),width=random.choice([1,2,3]))
F=Image.alpha_composite(F.convert('RGBA'),L.filter(ImageFilter.GaussianBlur(.7)))
# champignons
ch=dessine(taille(net(ouvre('champignon3')),h=62*S),clair=.85,crayon=.5,sat=1.12,flou=8);pose(ch,285,800);herbes(70,(238,790,335,806),V1,8,17)
# renard, tourné vers l'étang
re_=net(ouvre('renard35'),70,190);p=np.asarray(re_).copy();h,w=p.shape[:2];Y,X=np.mgrid[0:h,0:w];X=X/w;Y=Y/h;B=np.interp(Y,[.27,.30,.33,.42,.475,.585,.62,.80,.86,.905,.93],[.835,.822,.815,.80,.775,.70,.685,.688,.70,.755,.76]);p[...,3][(Y>.28)&(X>B)]=0;p[...,3]=cv2.GaussianBlur(p[...,3],(0,0),1.2);re_=Image.fromarray(p).transpose(Image.FLIP_LEFT_RIGHT);re_=dessine(taille(re_,h=226*S),clair=.86,crayon=.55,sat=1.12,flou=14);pose(re_,760,800);herbes(120,(680,790,850,808),V1,8,20)
# hirondelle : gorge rousse et tête bleue, comme en pleine lumière
hi=net(ouvre('h95'),50,160);hi=taille(hi,h=1000);p=np.asarray(hi).astype('f4').copy();h,w=p.shape[:2]
np.save('vrai/hi.npy',p.astype('u1'));Y,X=np.mgrid[0:h,0:w];X=X/w;Y=Y/h
v=p[...,:3].mean(2,keepdims=True)/255;tete=(np.clip(1-np.hypot((X-.875)/.115,(Y-.415)/.075),0,1)>0)[...,None]&(v<.5)
gorge=tete&((Y>.408+(X-.86)*.0)[...,None])&((X>.86)[...,None]);cap=tete&~gorge
p[...,:3]=np.where(gorge,np.array([190,84,44])*(.62+1.5*v),p[...,:3]);p[...,:3]=np.where(cap,np.array([34,62,136])*(.7+1.9*v),p[...,:3])
hi=Image.fromarray(np.clip(p,0,255).astype('u1'),'RGBA');hi=dessine(taille(hi,h=262*S),clair=.78,crayon=.6,sat=.85,flou=9);pose(hi,700,430,-6)
# papillon
pa=net(ouvre('papillon8'),80,200);pa=dessine(taille(pa,w=88*S),clair=.85,crayon=.5,sat=1.25,flou=8);pose(pa,268,372,24)
F=F.convert('RGB');F.save('planche.png')
SER=F.crop((int(Z*.065),int(Z*.05),int(Z*.965),int(Z*.95)))
for n,w,I in(('icone-512',512,SER),('icone-masque',512,F),('icone-192',192,SER)):I.resize((w,w),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.8,60,0)).save(n+'.png',optimize=True)
W=Image.new('RGB',(1300,900),(222,222,222));W.paste(F.resize((860,860),Image.LANCZOS),(20,20));x=900
for w in(192,96,48):
    m=Image.new('L',(w*4,w*4),0);ImageDraw.Draw(m).ellipse((0,0,w*4,w*4),fill=255);W.paste(F.crop((int(Z*.08),int(Z*.08),int(Z*.92),int(Z*.92))).resize((w,w),Image.LANCZOS),(x,340),m.resize((w,w)));x+=w+14
W.save('vue.png')
