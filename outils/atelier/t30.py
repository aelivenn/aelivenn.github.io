import os,time
from playwright.sync_api import sync_playwright
from PIL import Image
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.5,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block');g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' and 'TUNNEL' not in m.text else None);L=[]
    g.goto(U);g.wait_for_timeout(4000);g.set_input_files('#a-ph',[W+'film/'+f for f in('hulotte0.jpg','hulotte2.jpg','renard0.jpg','hulotte3.jpg','renard3.jpg')]);t=time.time();g.wait_for_selector('.viv,.res',timeout=200000);print(round(time.time()-t),'s');g.wait_for_timeout(1500);print(g.inner_text('#viv'),E);g.screenshot(path=W+'s.png',full_page=True)
    for i in range(len(g.query_selector_all('.viv article'))):g.query_selector_all('.viv article')[i].query_selector('.btn.p').click();g.wait_for_timeout(1200)
    g.wait_for_timeout(2500);print('page',g.inner_text('h1'),g.evaluate("document.querySelectorAll('img.apercu').length"));g.goto(U+'#/carnet');g.wait_for_timeout(1500);print(g.inner_text('#vue')[:200].replace('\n',' '),E)
    g.goto(U);g.wait_for_timeout(2500);g.set_input_files('#a-ph',W+'film/essai.webm');g.wait_for_selector('.viv,.res',timeout=200000);g.wait_for_timeout(1000);print('VIDEO IMPORTEE',g.inner_text('#viv')[:400].replace('\n',' '),E)
    b.close()
