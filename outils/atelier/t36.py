import os
from playwright.sync_api import sync_playwright
from PIL import Image
px=os.environ.get('HTTPS_PROXY');W='/home/claude/travail/';U='http://localhost:8123/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);g=b.new_page(viewport={'width':412,'height':1400},locale='fr-FR',ignore_https_errors=True);E=[];g.on('pageerror',lambda e:E.append(str(e)));L=[]
    def ph():g.screenshot(path=W+'s.png');L.append(Image.open(W+'s.png').convert('RGB'))
    g.goto(U+'#/explorer');g.wait_for_timeout(5000);g.evaluate("scrollTo(0,99999)");g.wait_for_timeout(4000);ph()
    for q in('poissons','insectes'):
        g.goto(U+'#/eau/'+q);g.wait_for_timeout(6000);print(q,g.eval_on_selector_all('#ew button','l=>l.map(x=>x.textContent)'),g.eval_on_selector_all('.chp','l=>l.map(x=>x.textContent)'));ph();g.click('#ep [data-p="0"]');g.wait_for_timeout(1500);print('  partout',g.eval_on_selector_all('#ew button','l=>l.map(x=>x.textContent)'))
    g.goto(U+'#/groupe/Insecta');g.wait_for_timeout(3000);print(g.eval_on_selector_all('.chp','l=>l.map(x=>x.textContent)'),E);b.close()
o=Image.new('RGB',(sum(x.width+8 for x in L),1400));x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.save(W+'s.png')
