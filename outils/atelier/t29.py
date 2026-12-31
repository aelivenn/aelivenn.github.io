import os,sys,time
from playwright.sync_api import sync_playwright
from PIL import Image
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture='+W+'film/film.mjpeg','--use-file-for-fake-audio-capture='+W+'film/film.wav']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.5,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block',permissions=['camera','microphone','geolocation'],geolocation={'latitude':43.4,'longitude':-1.57});g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' and 'TUNNEL' not in m.text else None);L=[]
    def ph(n,full=False):g.screenshot(path=W+'s.png',full_page=full);L.append(Image.open(W+'s.png').convert('RGB'));print(n,E);E.clear()
    g.goto(U);g.wait_for_timeout(4000);g.click('#d-photo');g.wait_for_timeout(2500);ph('appareil');g.click('[data-m=video]');g.wait_for_timeout(1500);g.click('#ap-o');g.wait_for_timeout(5000);ph('filme');g.wait_for_timeout(13500);g.click('#ap-o');g.wait_for_timeout(3000);ph('apres');g.click('#ap-x');t=time.time()
    g.wait_for_selector('.viv,.res',timeout=280000);print('analyse',round(time.time()-t),'s');g.wait_for_timeout(2500);ph('resultat',True);print(g.inner_text('#viv'))
    print(g.evaluate("(()=>{const v=document.querySelector('video.ma');return [v.duration,v.videoWidth,v.readyState]})()"))
    m=g.query_selector('.mo');m.click();g.wait_for_timeout(700);print('lecture à',g.evaluate("document.querySelector('video.ma').currentTime"))
    n=len(g.query_selector_all('.viv article'))
    for i in range(n):g.query_selector_all('.viv article')[i].query_selector('.btn.p').click();g.wait_for_timeout(1200)
    g.wait_for_timeout(3000);g.goto(U+'#/carnet/dates');g.wait_for_timeout(2500);ph('carnet');print(g.inner_text('#vue')[:300],E)
    b.close()
o=Image.new('RGB',(sum(x.width+8 for x in L),max(x.height for x in L)),'grey');x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.resize((o.width*6//10,o.height*6//10)).save(W+'s.png')
