import os
from playwright.sync_api import sync_playwright
from PIL import Image
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block')
    g=c.new_page();g.on('pageerror',lambda e:print('P',e));L=[]
    g.goto(U);g.wait_for_timeout(4000)
    for i,h in enumerate(['','explorer','e/5305','plus','traces/empreinte','apprendre','actus']):
        g.goto(U+'#/'+h);g.wait_for_timeout(9000 if h.startswith('e/') else 3000);g.screenshot(path=W+f'w{i}.png',full_page=True);x=Image.open(W+f'w{i}.png').convert('RGB');print(h,x.height);L.append(x.crop((0,0,x.width,min(2600,x.height))))
        if h.startswith('e/'):
            e=g.query_selector('.globe');
            if e:e.scroll_into_view_if_needed();g.wait_for_timeout(1500);e.screenshot(path=W+'globe.png')
    b.close()
o=Image.new('RGB',(sum(x.width+6 for x in L),2600),'grey');x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+6
o.resize((o.width*6//10,o.height*6//10)).save(W+'w.png')
