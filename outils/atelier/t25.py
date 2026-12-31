import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':1500},device_scale_factor=1.2,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block');g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:160]) if m.type=='error' else None);L=[]
    for i,h in enumerate(sys.argv[1:] or ['traces','traces/empreinte','traces/empreinte.42069','traces/taille','traces/mine','traces/plume']):
        g.goto(U+'#/'+h);g.wait_for_timeout(5000);g.screenshot(path=W+f's{i}.png');print(h,g.inner_text('#vue' if g.query_selector('#vue') else 'body')[:260].replace('\n',' | '),E);E.clear();L.append(Image.open(W+f's{i}.png').convert('RGB'))
    b.close()
o=Image.new('RGB',(sum(x.width+8 for x in L),L[0].height),'grey');x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.resize((o.width*7//10,o.height*7//10)).save(W+'s.png')
