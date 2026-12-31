import os
from playwright.sync_api import sync_playwright
from PIL import Image
px=os.environ.get('HTTPS_PROXY');W='/home/claude/travail/';U='http://localhost:8123/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':1500},locale='fr-FR',ignore_https_errors=True)
    c.route('https://geo.api.gouv.fr/**',lambda r:r.fulfill(status=200,content_type='application/json',body='[{"nom":"Bidart","centre":{"coordinates":[-1.59,43.44]}},{"nom":"Saint-Pée-sur-Nivelle","centre":{"coordinates":[-1.55,43.35]}}]'))
    g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));L=[]
    def ph():g.screenshot(path=W+'s.png');L.append(Image.open(W+'s.png').convert('RGB'))
    g.goto(U+'#/e/19898');g.wait_for_timeout(7000);print(g.inner_text('h1'));
    g.evaluate("document.querySelector('#obs').scrollIntoView()");g.click('[data-ob=ici]');g.wait_for_timeout(14000);print(g.inner_text('.plus1'),g.eval_on_selector_all('.cob summary','l=>l.slice(0,5).map(x=>x.textContent)'));g.evaluate("document.querySelector('#obs').scrollIntoView()");g.wait_for_timeout(600);ph()
    g.click('.cob summary');g.evaluate("document.querySelector('.cob').scrollIntoView()");g.wait_for_timeout(500);print(g.inner_text('.cob ul')[:400]);ph()
    g.evaluate("document.querySelector('[data-ob=fr]').click()");g.wait_for_selector('.deps',timeout=60000);g.wait_for_timeout(6000);g.evaluate("document.querySelector('.qui')?.setAttribute('open','')");g.evaluate("document.querySelector('#obs').scrollIntoView()");g.wait_for_timeout(400);ph();print(g.inner_text('.qui'),E);b.close()
o=Image.new('RGB',(sum(x.width+8 for x in L),1500));x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.save(W+'s.png')
