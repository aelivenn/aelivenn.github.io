import os
from playwright.sync_api import sync_playwright
exec(open('/home/claude/travail/carte.py').read().split("with sync_playwright")[0])
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/';H={'access-control-allow-origin':'*'}
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.3,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block')
    c.route('**/data.geopf.fr/wmts**',lambda r:r.fulfill(status=200,content_type='image/png',headers=H,body=T['bois' if 'MASQUE' in r.request.url else 'plan']));c.route('**/tile.openstreetmap.org/**',lambda r:r.fulfill(status=200,content_type='image/png',headers=H,body=T['plan']))
    c.route('**/data.geopf.fr/geocodage/reverse**',lambda r:r.fulfill(status=200,headers=H,content_type='application/json',body='{"features":[{"properties":{"city":"Bidart"}}]}'))
    c.route('**/geo.api.gouv.fr/**',lambda r:r.fulfill(status=200,headers=H,content_type='application/json',body='[]'))
    g=c.new_page();E=[];g.on('response',lambda r:print('HTTP',r.status,r.url[:90],r.url[-60:]) if r.status>=400 else None);g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None)
    g.goto(U+'#/carte');g.wait_for_timeout(4500);g.fill('#z-q','luberon');g.wait_for_timeout(3500);g.screenshot(path=W+'d1.png');print(g.inner_text('#z-l').replace('\n',' | '))
    g.tap('#z-l [data-i="0"]')
    for i in range(60):
        g.wait_for_timeout(1000)
        if g.query_selector('.z-f a.btn') or 'pas répondu' in g.inner_text('#z-r'):break
    print(i,'s',g.inner_text('#z-r'),E);g.screenshot(path=W+'d2.png')
    g.tap('.z-f a.btn');g.wait_for_timeout(3000);g.screenshot(path=W+'d3.png');print(g.inner_text('#res')[:400].replace('\n',' '))
    g.goto(U+'#/section/vautours');g.wait_for_timeout(1500);print(g.inner_text('#vue')[:260].replace('\n',' | '))
    g.tap('[data-m]');g.wait_for_timeout(9000);print('ce mois',g.inner_text('#nb'))
    g.goto(U+'#/explorer');g.wait_for_timeout(800);g.fill('#q','chouette');g.wait_for_timeout(900);print(g.inner_text('#res')[:500].replace('\n',' | '));g.fill('#q','')
    g.goto(U+'#/carte');g.wait_for_timeout(3000);g.tap('#z-d');g.wait_for_timeout(400);bx=g.query_selector('#z-c').bounding_box();cx,cy=bx['x']+200,bx['y']+230
    import math
    g.mouse.move(cx+110,cy);g.mouse.down()
    for k in range(1,40):g.mouse.move(cx+110*math.cos(k/40*6.28),cy+90*math.sin(k/40*6.28))
    g.screenshot(path=W+'d4.png');g.mouse.up()
    for i in range(60):
        g.wait_for_timeout(1000)
        if g.query_selector('.z-f a.btn') or 'pas répondu' in g.inner_text('#z-r'):break
    print(i,'s',g.inner_text('#z-r'));g.screenshot(path=W+'d5.png');print(E);b.close()
from PIL import Image
L=[Image.open(W+f'd{i}.png').convert('RGB') for i in (1,2,3,4,5)];o=Image.new('RGB',(sum(x.width+8 for x in L),L[0].height));x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.resize((o.width*7//10,o.height*7//10)).save(W+'d.png')
