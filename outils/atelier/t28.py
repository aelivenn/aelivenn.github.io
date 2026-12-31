import os,sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
exec(open('/home/claude/travail/carte.py').read().split("with sync_playwright")[0])
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/';HH={'access-control-allow-origin':'*'}
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.5,is_mobile=True,has_touch=True,locale='fr-FR',timezone_id='Europe/Paris',ignore_https_errors=True,service_workers='block',geolocation={'latitude':43.40,'longitude':-1.57,'accuracy':8},permissions=['geolocation'])
    c.route('**/data.geopf.fr/wmts**',lambda r:r.fulfill(status=200,content_type='image/png',headers=HH,body=T['bois' if 'MASQUE' in r.request.url else 'plan']))
    import math
    c.route('**/data.geopf.fr/altimetrie/**',lambda r:r.fulfill(status=200,headers=HH,content_type='application/json',body=json.dumps({'elevations':[round(60+40*math.sin(i/9),1) for i in range(r.request.url.split('lon=')[1].split('&')[0].count('%7C')+1)]})))
    g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:160]) if m.type=='error' and 'TUNNEL' not in m.text else None);L=[]
    def ph(n,full=False):g.screenshot(path=W+'s.png',full_page=full);x=Image.open(W+'s.png').convert('RGB');L.append(x);print(n,E);E.clear()
    # horloge acceleree
    g.add_init_script("const d0=Date.now(),N=Date.now.bind(Date);Date.now=()=>d0+(N()-d0)*60;")
    def va(x,y):c.set_geolocation({'latitude':43.40+y/111320,'longitude':-1.57+x/80900,'accuracy':8});g.wait_for_timeout(260)
    g.goto(U+'#/balade');g.wait_for_timeout(2500);ph('debut');g.click('#b-g');g.wait_for_timeout(1500)
    for y in range(0,320,20):va(0,y)
    for x in range(0,240,20):va(x,320)
    for y in range(320,160,-20):va(240,y)
    g.wait_for_timeout(500);ph('route');g.click('#r-ret');g.wait_for_timeout(800);ph('retour')
    for y in range(160,260,20):va(240,y)
    print(g.inner_text('#r-r').replace('\n',' | '));va(300,260);va(330,260);va(340,262);ph('perdu');print(g.inner_text('#r-r').replace('\n',' | '))
    for y in range(260,320,20):va(240,y)
    for x in range(240,0,-20):va(x,320)
    for y in range(320,-1,-20):va(0,y)
    print(g.inner_text('#r-r').replace('\n',' | '));ph('fini')
    g.click('#r-po');g.wait_for_timeout(400);ph('poche');g.evaluate("(()=>{const i=document.querySelector('.poche input');i.value=100;i.oninput()})()");g.wait_for_timeout(300)
    g.click('#r-f');g.wait_for_timeout(4000);ph('fiche',True);print(g.inner_text('.nq').replace('\n',' '));s=g.get_attribute('#i-i','src');d=g.evaluate("async s=>{const b=await (await fetch(s)).arrayBuffer();return btoa(String.fromCharCode(...new Uint8Array(b).slice(0,900000)).slice(0,900000))}" if False else "async s=>{const b=await (await fetch(s)).blob();return await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)})}",s);import base64;open(W+'insta.jpg','wb').write(base64.b64decode(d.split(',')[1]));x=Image.open(W+'insta.jpg');L.append(x.resize((x.width*915*3//2//x.height,915*3//2)))
    print(E);b.close()
o=Image.new('RGB',(sum(x.width+8 for x in L),max(x.height for x in L)),'grey');x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.resize((o.width*5//10,o.height*5//10)).save(W+'s.png');print(o.size)
