import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
px=os.environ.get('HTTPS_PROXY');U='http://localhost:8123/';W='/home/claude/travail/'
Z="""async()=>{const n=(await indexedDB.databases())[0].name;const d=await new Promise(s=>{const q=indexedDB.open(n);q.onsuccess=()=>s(q.result)});const t=d.transaction('reglages','readwrite');const z=(nom,x,y,k)=>({nom,g:[[[x,y],[x+k,y],[x+k*1.2,y+k],[x,y+k*.8],[x,y]]],n:[[12716,40],[42069,12]],total:900,mois:{},le:1});const l=[z('Parc naturel régional du Luberon',5.1,43.7,.5),z('Ma zone, vers Ainhoa',-1.5,43.3,.1),z('Annecy',6.1,45.9,.1)];t.objectStore('reglages').put(l,'zones');t.objectStore('reglages').put(l[0],'zone');t.objectStore('reglages').put(3,'portee');await new Promise(s=>t.oncomplete=s)}"""
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':px,'bypass':'localhost'},args=['--ignore-certificate-errors']);c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.5,is_mobile=True,has_touch=True,locale='fr-FR',ignore_https_errors=True,service_workers='block');g=c.new_page();E=[];g.on('pageerror',lambda e:E.append('P '+str(e)));g.on('console',lambda m:E.append(m.text[:160]) if m.type=='error' and 'TUNNEL' not in m.text else None);L=[]
    def ph(n):g.screenshot(path=W+'s.png');L.append(Image.open(W+'s.png').convert('RGB'));print(n,E);E.clear()
    g.goto(U);g.wait_for_timeout(5000);ph('accueil');g.click('.fl.d');g.wait_for_timeout(1500);g.click('.fl.d');g.wait_for_timeout(1500);print('diapos',g.evaluate("[document.querySelectorAll('.car figure').length,document.querySelector('.car').scrollLeft/412]"));g.evaluate("scrollTo(0,420)");ph('diapo 3')
    g.click('[data-a=non]');g.wait_for_timeout(2500);print('oestu',g.query_selector('.ouestu'));g.evaluate(Z);g.reload();g.goto(U+'#/explorer');g.wait_for_timeout(5000);ph('explorer')
    g.goto(U+'#/endroits');g.wait_for_timeout(1500);ph('endroits');q=g.query_selector('[data-i="1"]').bounding_box();g.mouse.move(q['x']+90,q['y']+30);g.mouse.down();g.wait_for_timeout(800);g.mouse.up();g.wait_for_timeout(300);ph('suppr');g.click('.ask [data-o]');g.wait_for_timeout(600);print('reste',g.evaluate("document.querySelectorAll('.end').length"),g.url)
    g.goto(U+'#/explorer');g.wait_for_timeout(1500);q=g.query_selector('[data-zo]').bounding_box();g.mouse.move(q['x']+60,q['y']+20);g.mouse.down();g.wait_for_timeout(800);g.mouse.up();g.click('.ask [data-o]');g.wait_for_timeout(1500);print('apres',g.inner_text('.zos'));E and print(E)
    g.goto(U+'#/section/rapaces-nuit');g.wait_for_timeout(1500);print('explorer',g.inner_text('#nb'))
    for h in ['apprendre','apprendre/rapaces-nuit','jeux','apprendre/chant','apprendre/chant-rapaces-nuit','apprendre/photo','apprendre/coleopteres.3','apprendre/indice-carnivores']:
        g.goto(U+'#/'+h);g.wait_for_timeout(2500);print(h,'|',g.inner_text('#vue')[:330].replace('\n',' | '),E);E.clear()
        if h in('apprendre/rapaces-nuit','apprendre/chant','apprendre/coleopteres.3'):ph(h)
    b.close()
o=Image.new('RGB',(sum(x.width+8 for x in L),L[0].height),'grey');x0=0
for x in L:o.paste(x,(x0,0));x0+=x.width+8
o.resize((o.width*5//10,o.height*5//10)).save(W+'s.png')
