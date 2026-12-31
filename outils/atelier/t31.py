import os,sys,time,json;sys.path.insert(0,'/home/claude/travail')
from playwright.sync_api import sync_playwright
from meteo_faux import pose
from PIL import Image
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture='+W+'film/film.mjpeg']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.5,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,permissions=['camera','geolocation','notifications'],geolocation={'latitude':43.4,'longitude':-1.57});pose(c);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' and 'TUNNEL' not in m.text and 'Failed to load' not in m.text else None);L=[]
    def ph(n):g.screenshot(path=W+'s.png');L.append(Image.open(W+'s.png').convert('RGB'));print(n,E);E.clear()
    g.goto(U);g.wait_for_timeout(9000);print('sw',g.evaluate("navigator.serviceWorker.getRegistration().then(r=>[!!r?.active,!!r?.periodicSync])"));g.evaluate("document.documentElement.style.scrollBehavior='auto';scrollTo(0,420)");g.wait_for_timeout(500);ph('accueil');print(g.inner_text('#h-v'))
    g.goto(U+'#/alertes');g.wait_for_timeout(1500);g.click('[data-k=saison]');g.wait_for_timeout(1500);g.click('[data-k=nuit]');g.wait_for_timeout(1500);ph('alertes')
    print(g.evaluate("(async()=>{const d=await new Promise(r=>{const q=indexedDB.open('aelivenn');q.onsuccess=()=>r(q.result)});const v=await new Promise(r=>{const q=d.transaction('reglages').objectStore('reglages').get('rendezvous');q.onsuccess=()=>r(q.result)});return v.map(x=>x.m+1+' '+x.t+' : '+x.d)})()"))
    print('fond',g.evaluate("(async()=>{const l=[];const r={showNotification:(t,o)=>{l.push({title:t,body:o.body})}};const n=await Veille.veille(r);const n2=await Veille.veille(r);return [n,l.map(x=>x.title+' | '+x.body),n2]})()"),E)
    g.goto(U+'#/coin');g.wait_for_timeout(1000);g.click('#k-n');g.wait_for_timeout(2500);g.click('#ap-o');g.wait_for_timeout(2500);g.fill('#k-no','Le vieux chêne');g.wait_for_timeout(6000);g.click('#k-r');g.wait_for_timeout(2500);ph('vise');g.click('#ap-o');g.wait_for_timeout(2500);ph('coin');g.goto(U+'#/coin');g.wait_for_timeout(1000);ph('liste')
    r=g.evaluate("(async()=>{const m=await import('/app/garde.js');return Object.keys(m)})()");print(r,E)
    b.close()
o=Image.new('RGB',(sum(x.width+8 for x in L),L[0].height),'grey');x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.resize((o.width*6//10,o.height*6//10)).save(W+'s.png')
