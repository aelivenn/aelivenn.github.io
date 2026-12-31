import os,sys;sys.path.insert(0,'/home/claude/travail')
from playwright.sync_api import sync_playwright
from meteo_faux import pose
exec(open('/home/claude/travail/carte.py').read().split("with sync_playwright")[0])
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/';HH={'access-control-allow-origin':'*'}
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.3,is_mobile=True,has_touch=True,locale='fr-FR',timezone_id='Europe/Paris',ignore_https_errors=True,service_workers='block')
    c.route('**/data.geopf.fr/wmts**',lambda r:r.fulfill(status=200,content_type='image/png',headers=HH,body=T['bois' if 'MASQUE' in r.request.url else 'plan']));c.route('**/tile.openstreetmap.org/**',lambda r:r.fulfill(status=200,content_type='image/png',headers=HH,body=T['plan']));c.route('**/data.geopf.fr/geocodage/reverse**',lambda r:r.fulfill(status=200,headers=HH,content_type='application/json',body='{"features":[{"properties":{"city":"Ainhoa"}}]}'))
    pose(c);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None);L=[]
    for i,h in enumerate(['comparer','jours','ciel','mer']):
        g.goto(U+'#/meteo/'+h);g.wait_for_timeout(9000 if h=='ciel' else 4000);
        if h=='ciel':g.evaluate("document.querySelector('[data-r=\"20\"]').click()");g.wait_for_timeout(9000);print(g.inner_text('#lp-t'));g.evaluate("scrollTo(0,0)")
        g.screenshot(path=W+f's{i}.png',full_page=True);print(h,g.inner_text('#m-z')[:700].replace('\n',' | '),E);E.clear();x=Image.open(W+f's{i}.png').convert('RGB');L.append(x)
    b.close()
L2=[L[0],L[1]]+[L[2].crop((0,k,L[2].width,min(L[2].height,k+1750))) for k in range(0,L[2].height,1750)]+[L[3]];o=Image.new('RGB',(sum(x.width+8 for x in L2),1750),'grey');x0=0
for x in L2:o.paste(x.crop((0,0,x.width,1750)),(x0,0));x0+=x.width+8
o.resize((o.width*6//10,o.height*6//10)).save(W+'s.png');print(o.size)
