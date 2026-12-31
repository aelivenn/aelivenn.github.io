# Essai loin de chez lui : téléphone à Madrid, photo d'une pie bleue, son, lieu choisi à la main, qui croiser.
import time,os,json,io,urllib.request
from playwright.sync_api import sync_playwright
exec(open('carte.py').read().split("with sync_playwright")[0])
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/'
H={'access-control-allow-origin':'*'}
def geo(r):
    u=r.request.url
    if 'completion' in u:return r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps({'results':[{'fulltext':'Rue de Madrid, 75008 Paris','x':2.32,'y':48.88},{'fulltext':'Avenue de Madrid, 92200 Neuilly','x':2.25,'y':48.88}]}))
    T1.append('ign');r.fulfill(status=200,content_type='image/png',headers=H,body=T['bois' if 'MASQUE' in u else 'plan'])
T1=[]
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.5,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,permissions=['geolocation'],geolocation={'latitude':40.4168,'longitude':-3.7038},service_workers='block')
    c.route('**/data.geopf.fr/**',geo);c.route('**/tile.openstreetmap.org/**',lambda r:(T1.append('osm'),r.fulfill(status=200,content_type='image/png',headers=H,body=T['plan'])))
    c.route('**/geocoding-api.open-meteo.com/**',lambda r:r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps({'results':[{'name':'Madrid','latitude':40.4165,'longitude':-3.70256,'country':'Espagne','country_code':'ES','admin1':'Madrid','population':3255944},{'name':'Madrid','latitude':4.73,'longitude':-74.26,'country':'Colombie','country_code':'CO','admin1':'Cundinamarca','population':50000}]})))
    c.route('**/api.open-meteo.com/**',lambda r:r.fulfill(status=200,headers=H,content_type='application/json',body='{"current":{"temperature_2m":8,"wind_speed_10m":5,"wind_direction_10m":10,"cloud_cover":20,"precipitation":0}}'))
    g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' else None)
    g.goto(U);g.wait_for_timeout(4000);print('accueil',E[:4]);E.clear()
    def attend(s,q):
        t=time.time()
        for _ in range(240):
            g.wait_for_timeout(500);x=g.evaluate(f"document.querySelector('{s}')?.innerText||''")
            if g.query_selector('.res') or 'pas réussi' in x or 'réseau' in x:break
        print(q,round(time.time()-t,1),'s',x[:420].replace('\n',' | '),E[:5]);E.clear()
    with g.expect_file_chooser(timeout=5000) as fc:g.tap('label:has-text("Analyser une photo")')
    fc.value.set_files('/tmp/madrid.jpg');g.wait_for_timeout(2500);g.screenshot(path='m1.png')
    g.tap('[data-ou]');g.wait_for_timeout(800);g.tap('[data-a=carte]');g.wait_for_timeout(2500);print('France :',set(T1));T1.clear()
    g.fill('#pl-q','madrid');g.wait_for_timeout(1200);g.screenshot(path='m2.png');print(g.inner_text('#pl-l').replace('\n',' | '))
    g.tap('#pl-l [data-i="0"]');g.wait_for_timeout(1500);g.screenshot(path='m3.png');print('Madrid :',set(T1),T1.count('ign'));g.tap('#pl-ok');g.wait_for_timeout(1200);print(g.inner_text('#o-l').replace('\n',' | '),'|',g.input_value('#nl'))
    g.tap('[data-k=faune]');attend('#rep','photo');g.wait_for_timeout(2500);g.screenshot(path='m4.png')
    g.tap('[data-f="1"]');g.wait_for_timeout(3000);print(g.inner_text('.res-c').replace('\n',' | '));g.tap('[data-f="-1"]');g.wait_for_timeout(600)
    u=g.url;g.tap('[data-ok]');g.wait_for_timeout(1500);print('carnet :',g.inner_text('h1'));g.reload();g.wait_for_timeout(4000);g.goto(U+'#/carnet');g.wait_for_timeout(1500);g.screenshot(path='m5.png')
    g.goto(U+'#/croiser');g.wait_for_timeout(14000);g.screenshot(path='m6.png',full_page=True);print('croiser',g.inner_text('#vue')[:300].replace('\n',' | '),E[:4]);E.clear()
    g.goto(U+'#/');g.wait_for_timeout(1500)
    with g.expect_file_chooser(timeout=5000) as fc:g.tap('label:has-text("Analyser un son")')
    fc.value.set_files('/tmp/chant.mp3');attend('#prop','son sans lieu')
    g.tap('[data-a=ici]');g.wait_for_timeout(1500);g.tap('#quis');g.wait_for_timeout(500);attend('#prop','son à Madrid');g.screenshot(path='m7.png')
    b.close()
