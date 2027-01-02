"""Logo choisi le 2 janvier 2027 : chouette, sapin, renard, resserrés pour rester lisibles en tout petit. Source : illustration fournie par lui."""
import sys,numpy as np
from PIL import Image,ImageFilter
from PIL import ImageDraw
S=Image.open(sys.argv[1]).convert('RGB');T=S.copy();D=ImageDraw.Draw(T);px=S.getpixel((950,600));D.rectangle((372,430,572,500),fill=px);D.rectangle((706,1318,1100,1600),fill=px) # le sapin seul : on cache la chouette et le renard
fond=(21,56,41)
def sujet(b,k,S=S):
    c=S.crop(b);a=np.asarray(c,'f4');bord=np.median(np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)]),0)
    d=np.abs(a-bord).max(2);al=np.clip((d-9)/14,0,1);m=Image.fromarray((al*255).astype('uint8'));
    # bouche les petits trous à l'intérieur du sujet
    f=m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9));m=Image.fromarray(np.maximum(np.asarray(m),np.asarray(f)))
    n=(round(c.width*k),round(c.height*k));return c.resize(n,Image.LANCZOS),m.resize(n,Image.LANCZOS)
def compose(z):
    im=Image.new('RGB',(1024,1024),fond);g=np.asarray(im,'f4').copy();y=np.linspace(1.12,.86,1024)[:,None,None];im=Image.fromarray(np.clip(g*y,0,255).astype('uint8'))
    def pose(b,k,cx,cy,S=S):
        c,m=sujet(b,k*z,S);im.paste(c,(round(512+(cx-512)*z-c.width/2),round(512+(cy-512)*z-c.height/2)),m)
    pose((372,446,906,1560),.80,560,530,T);pose((178,172,576,492),1.42,318,300);pose((712,1336,1078,1562),1.36,730,820);return im
a=compose(1.0);a.save('/tmp/logo.png')
for n in(192,512):a.resize((n,n),Image.LANCZOS).save(f'app/logo-{n}.png',optimize=True)
compose(.7).resize((512,512),Image.LANCZOS).save('app/logo-masque.png',optimize=True)
