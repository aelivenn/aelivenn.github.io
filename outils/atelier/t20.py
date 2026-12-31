import os
from playwright.sync_api import sync_playwright
from PIL import Image
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block')
    g=c.new_page();g.on('pageerror',lambda e:print('P',e));L=[]
    for i,h in enumerate(['album','album/papillons-jour','album/ongules','album/coccinelles','herbier','herbier/arbres','herbier/orchidees','herbier/bolets']):
        g.goto(U+'#/'+h);g.wait_for_timeout(2500 if i else 5000);g.screenshot(path=W+f'r{i}.png',full_page=True);x=Image.open(W+f'r{i}.png').convert('RGB');L.append(x.crop((0,0,x.width,min(1500,x.height))))
    b.close()
o=Image.new('RGB',(sum(x.width+6 for x in L),1500),'grey');x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+6
o.resize((o.width*6//10,o.height*6//10)).save(W+'r.png')
