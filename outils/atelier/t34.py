import os,sys;sys.path.insert(0,'/home/claude/travail')
from playwright.sync_api import sync_playwright
W='/home/claude/travail/';U='http://localhost:8123/';px=os.environ.get('HTTPS_PROXY')
S="""(async()=>{const d=await new Promise(r=>{const q=indexedDB.open('aelivenn');q.onsuccess=()=>r(q.result)});const t=d.transaction('reglages','readwrite'),s=t.objectStore('reglages');s.put([{nom:"forêt d'Ahetze",lat:43.41,lon:-1.57}],'lieux');s.put({nom:'Forêt d’Ahetze',lat:43.405,lon:-1.572},'balade');s.put([{nom:'Forêt d’Ahetze',g:[[[-1.6,43.4],[-1.55,43.4],[-1.55,43.42],[-1.6,43.4]]],n:[],total:0,mois:{}},{nom:'Parc des Pyrénées',g:[[[-0.6,42.8],[-0.1,42.8],[-0.1,42.9],[-0.6,42.8]]],n:[],total:0,mois:{}}],'zones');await new Promise(r=>t.oncomplete=r)})()"""
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},locale='fr-FR',ignore_https_errors=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
    g.goto(U);g.wait_for_timeout(3000);g.evaluate(S);g.reload();g.wait_for_timeout(3000)
    L=lambda q:g.eval_on_selector_all(q,"l=>l.map(x=>x.textContent)")
    def long(q):
        g.locator(q).scroll_into_view_if_needed();x=g.locator(q).bounding_box();g.mouse.move(x['x']+30,x['y']+15);g.mouse.down();g.wait_for_timeout(700);g.mouse.up();g.wait_for_timeout(300)
    g.goto(U+'#/proteges');g.wait_for_timeout(2500);print('protégées',L('#pz button'));g.screenshot(path=W+'s1.png')
    g.goto(U+'#/endroits');g.wait_for_timeout(1500);print('endroits',L('.ends b'));g.goto(U+'#/e/41812');g.wait_for_timeout(4000);print('boutons',[x.strip() for x in L('#vue button')][:12])
    g.evaluate("[...document.querySelectorAll('button')].find(b=>/vu/i.test(b.textContent)&&b.offsetParent)?.click()");g.wait_for_timeout(2000);print('je l’ai vu',L('.mll button'));g.screenshot(path=W+'s.png')
    if g.locator('.mll [data-t="1"]').count():long('.mll [data-t="1"]');print('question',L('.ask b'));g.click('.ask [data-o]');g.wait_for_timeout(700);print('après',L('.mll button'))
    g.goto(U+'#/proteges');g.wait_for_timeout(2500);long('#pz [data-i="1"]');print(L('.ask b'));g.click('.ask [data-o]');g.wait_for_timeout(2500);print('protégées après',L('#pz button'),E);b.close()
