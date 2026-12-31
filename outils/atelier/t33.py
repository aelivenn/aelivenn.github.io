import os,sys,json;sys.path.insert(0,'/home/claude/travail')
from playwright.sync_api import sync_playwright
W='/home/claude/travail/';U='http://localhost:8123/';px=os.environ.get('HTTPS_PROXY')
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':412,'height':915},locale='fr-FR',ignore_https_errors=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
    for i in sys.argv[1:]:
        g.goto(U+'#/e/'+i);g.wait_for_timeout(9000);z=g.locator('section',has=g.locator('h2',has_text="L'écouter"));print(i,g.inner_text('h1'),'|',z.first.inner_text().replace('\n',' / ')[:300] if z.count() else 'pas de section')
        k=g.locator('.jouer')
        if k.count():k.first.click();g.wait_for_timeout(1500);print('   joue',g.evaluate("document.querySelector('.jouer').innerHTML.length"))
    print(E);b.close()
