import os,sys
from playwright.sync_api import sync_playwright
exec(open('/home/claude/travail/carte.py').read().split("with sync_playwright")[0])
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/';H={'access-control-allow-origin':'*'}
sp=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.5,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block')
    c.route('**/data.geopf.fr/**',lambda r:r.fulfill(status=200,content_type='image/png',headers=H,body=T['bois' if 'MASQUE' in r.request.url else 'plan']));c.route('**/tile.openstreetmap.org/**',lambda r:r.fulfill(status=200,content_type='image/png',headers=H,body=T['plan']))
    g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None)
    g.goto(U+'#/e/'+sp);g.wait_for_timeout(12000)
    g.evaluate("document.querySelector('#ouvu').scrollIntoView()");g.wait_for_timeout(7000);g.screenshot(path=W+'c1.png');print(g.inner_text('#ouvu')[:900])
    g.evaluate("document.querySelector('#cm').scrollIntoView({block:'center'})")
    for i in range(80):
        g.wait_for_timeout(1000);x=g.inner_text('.cm-m') if g.query_selector('.cm-m') else ''
        if 'Je lis' not in x and x:break
    print(i,x);g.wait_for_timeout(2500);g.screenshot(path=W+'c2.png');g.evaluate("(()=>{const i=document.querySelector('.cm input');i.value=5;i.oninput()})()");g.wait_for_timeout(2500);g.screenshot(path=W+'c3.png');print(E);b.close()
from PIL import Image
L=[Image.open(W+f'c{i}.png').convert('RGB') for i in (1,2,3)];o=Image.new('RGB',(sum(x.width+8 for x in L),L[0].height));x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.resize((o.width*7//10,o.height*7//10)).save(W+'c.png')
