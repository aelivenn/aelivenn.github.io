import os
from playwright.sync_api import sync_playwright
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.2,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block')
    c.route('**/data.geopf.fr/geocodage/reverse**',lambda r:r.fulfill(status=200,headers={'access-control-allow-origin':'*'},content_type='application/json',body='{"features":[{"properties":{"city":"Ahetze"}}]}'))
    g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None)
    g.goto(U);g.wait_for_timeout(4000);g.screenshot(path=W+'q1.png',full_page=True)
    g.evaluate("""async()=>{const B=await import('/app/base.js');const K=await (await fetch('/donnees/catalogue.json')).json();const f=async(n,id,ph,ex)=>{const r=K.e.find(r=>r[1]===n);let photos=[];if(ph){const u=`https://inaturalist-open-data.s3.amazonaws.com/photos/${r[9][0]}/medium.${r[9][1]}`;photos=[await (await fetch(u)).blob()]}await B.mets('obs',{id,quand:new Date(Date.now()-ex*864e5).toISOString(),photos,sons:[],texte:'',nb:'',e:{i:r[0],l:r[1],f:r[2]},lieu:{lat:43.41,lon:-1.57},entendu:!ph})};await f('Falco tinnunculus',1,true,3);await f('Milvus milvus',2,true,1);await f('Buteo buteo',3,false,0);await f('Quercus robur',4,true,0);await B.mets('obs',{id:5,quand:new Date().toISOString(),photos:[],sons:[],texte:'',nb:'',e:{i:19890,l:'Strix nebulosa',f:'chouette lapone',g:0,a:[3,19350,19728]},lieu:{lat:60,lon:20,nom:'Finlande'}})}""")
    for i,h in enumerate(['album','album/rapaces-jour','herbier','herbier/arbres','album/voyage','carnet','quete']):
        g.goto(U+'#/'+h);g.wait_for_timeout(5200);g.screenshot(path=W+f'q{i+2}.png');print(h,g.inner_text('#vue')[:260].replace('\n',' | '),E);E.clear()
    g.tap('#q-d');g.wait_for_timeout(700);g.screenshot(path=W+'q9.png');print(g.inner_text('#vue')[:300].replace('\n',' | '))
    for _ in range(3):g.tap('#q-a');g.wait_for_timeout(400);print(g.inner_text('h1'))
    g.goto(U+'#/');g.wait_for_timeout(1500);print(g.inner_text('#h-q'));print(E);b.close()
from PIL import Image
for n,l in(('qa',(1,2,3,4,5)),('qb',(6,7,8,9))):
    L=[Image.open(W+f'q{i}.png').convert('RGB') for i in l];L=[x.crop((0,0,x.width,min(x.height,1500))) for x in L];o=Image.new('RGB',(sum(x.width+8 for x in L),max(x.height for x in L)),'grey');x0=0
    for x in L:o.paste(x,(x0,0));x0+=x.width+8
    o.resize((o.width*7//10,o.height*7//10)).save(W+n+'.png')
