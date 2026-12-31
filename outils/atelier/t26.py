import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/'
OB="""async()=>{const r=indexedDB.databases?await indexedDB.databases():[];const n=r[0].name;const d=await new Promise(s=>{const q=indexedDB.open(n);q.onsuccess=()=>s(q.result)});const t=d.transaction('obs','readwrite');const o=(id,q,lat,lon,i,l,f,nom)=>t.objectStore('obs').put({id,quand:q,photos:[],sons:[],lieu:{lat,lon,...(nom?{nom}:{})},e:{i,l,f},texte:'',nb:1});o(1,'2026-12-20T10:00:00Z',43.42,-1.57,42069,'Vulpes vulpes','Renard roux','Ahetze');o(2,'2026-10-12T10:00:00Z',48.6,-2.3,12716,'Turdus merula','Merle noir','Cap Fréhel');o(3,'2026-10-14T10:00:00Z',48.6,-2.3,42069,'Vulpes vulpes','Renard roux','Cap Fréhel');o(4,'2026-08-02T10:00:00Z',64.1,-21.9,12716,'Turdus merula','Merle noir','Reykjavik');await new Promise(s=>t.oncomplete=s)}"""
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':1300},device_scale_factor=1.2,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block');g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:160]) if m.type=='error' else None);L=[]
    g.goto(U);g.wait_for_timeout(3500);g.evaluate(OB)
    for i,(h,w,y) in enumerate([('traces',12500,0),('carte',4000,500),('carnet',4000,0),('groupe/Aves',4000,0),('section/renards',4000,0),('e/42069',6000,3300)]):
        g.goto(U+'#/'+h);g.wait_for_timeout(w)
        if y:g.evaluate(f"document.documentElement.style.scrollBehavior='auto';scrollTo(0,{y})");g.wait_for_timeout(1500)
        g.screenshot(path=W+f's{i}.png');print(h,E);E.clear();L.append(Image.open(W+f's{i}.png').convert('RGB'))
    b.close()
o=Image.new('RGB',(sum(x.width+8 for x in L),L[0].height),'grey');x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.resize((o.width*7//10,o.height*7//10)).save(W+'s.png')
