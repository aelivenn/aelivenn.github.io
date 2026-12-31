import sys
from playwright.sync_api import sync_playwright
import os
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.2,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block')
    g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None)
    g.goto(U+'#/explorer');g.wait_for_timeout(4500)
    for q in ('chouette','chouette cendrée','rapace nocturne','chêne','mésanges','hibou','chuette','papillon de nuit','singe','cheval','dame blanche'):
        g.fill('#q',q);g.wait_for_timeout(900);print(q,'→',g.inner_text('#res .petit').split('\n')[0],'|',', '.join(g.eval_on_selector_all('#l b','l=>l.slice(0,14).map(x=>x.textContent)')));
        if q=='chouette':g.screenshot(path='/home/claude/travail/n1.png')
    g.fill('#q','');g.wait_for_timeout(500)
    for k in (0,1,2):
        g.tap(f'[data-p="{k}"]');g.wait_for_timeout(1500);print(k,g.inner_text('#res')[:420].replace('\n',' '));g.screenshot(path=f'/home/claude/travail/n{k+2}.png')
    g.goto(U+'#/groupe/Aves');g.wait_for_timeout(2500);g.screenshot(path='/home/claude/travail/n5.png');print(g.inner_text('#vue')[:300].replace('\n',' '))
    g.goto(U+'#/section/rapaces-nuit');g.wait_for_timeout(2000);g.screenshot(path='/home/claude/travail/n6.png');print(g.inner_text('#nb'),g.eval_on_selector_all('#l b','l=>l.slice(0,30).map(x=>x.textContent)'))
    g.goto(U+'#/e/19890');g.wait_for_timeout(6000);g.screenshot(path='/home/claude/travail/n7.png',full_page=True);print(g.inner_text('#vue')[:700].replace('\n',' | '))
    print(E);b.close()
