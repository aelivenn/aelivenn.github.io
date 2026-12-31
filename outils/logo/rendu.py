from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageFilter,ImageChops,ImageEnhance
import numpy as np
s=open('logo4.svg').read()
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1024,'height':1024});g.set_content(f'<style>body{{margin:0}}svg{{display:block;width:1024px;height:1024px}}</style>{s}');g.screenshot(path='g.png');b.close()
a=Image.open('g.png').convert('RGB')
# aspect peint : on fond un peu les traits, on garde le net, puis lumière chaude, vignette et grain fin
d=a.filter(ImageFilter.MedianFilter(3));f=np.asarray(Image.blend(a,d,.6),'f4')/255
y,x=np.mgrid[0:1024,0:1024]/1024
l=np.exp(-(((x-.24)**2+(y-.52)**2)/.12));f=f*(1+.16*l[...,None]*np.array([1,.86,.55]))
h=np.asarray(a.filter(ImageFilter.GaussianBlur(26)),'f4')/255;f=1-(1-f)*(1-.16*h*np.array([1,.9,.7]))
v=1-.34*np.clip(((x-.5)**2+(y-.5)**2)*2-.22,0,1);f*=v[...,None]
r=np.random.RandomState(3);n=np.asarray(Image.fromarray((r.rand(512,512)*255).astype('u1')).resize((1024,1024),Image.BICUBIC),'f4')/255-.5;f+=n[...,None]*.045
A=Image.fromarray((np.clip(f,0,1)*255).astype('u1'));A=ImageEnhance.Contrast(A).enhance(1.05)
for n,w in(('icone-512',512),('icone-masque',512),('icone-192',192)):A.resize((w,w),Image.LANCZOS).save(n+'.png',optimize=True)
V=Image.new('RGB',(1040,620),(221,221,221));V.paste(A.resize((600,600),Image.LANCZOS),(10,10));xx=630
for w in(192,96,48):
    m=Image.new('L',(w*4,w*4),0);from PIL import ImageDraw;ImageDraw.Draw(m).ellipse((0,0,w*4,w*4),fill=255);V.paste(A.resize((w,w),Image.LANCZOS),(xx,300),m.resize((w,w)));xx+=w+14
V.save('vue.png')
