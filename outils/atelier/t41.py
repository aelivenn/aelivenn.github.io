from playwright.sync_api import sync_playwright as P
with P() as p:
    import shutil;shutil.rmtree('/tmp/prof',ignore_errors=True);b=c=p.chromium.launch_persistent_context('/tmp/prof',channel='chromium',viewport={'width':412,'height':915},locale='fr-FR');g=c.new_page();c.grant_permissions(['notifications'],origin='http://localhost:8123');er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));U='http://localhost:8123/'
    g.goto(U);g.wait_for_timeout(4000)
    g.evaluate("""(async()=>{const d=await new Promise(r=>{const q=indexedDB.open('aelivenn');q.onsuccess=()=>r(q.result)});const t=d.transaction(['obs','reglages'],'readwrite');[['a','Forêt d’Ahetze',43.41,-1.57],['b','Parc de Bidart',43.44,-1.59],['c','Lac de Mouriscot',43.45,-1.55]].forEach(([i,n,a,o])=>t.objectStore('obs').put({id:i,d:Date.now(),lieu:{nom:n,lat:a,lon:o},e:{i:13094,l:'Erithacus rubecula',f:'Rougegorge familier'}}));t.objectStore('reglages').put({vent:1,soir:1},'alertes');t.objectStore('reglages').put([{nom:'Forêt d’Ahetze',lat:43.41,lon:-1.57},{nom:'Parc de Bidart',lat:43.44,lon:-1.59},{nom:'Lac de Mouriscot',lat:43.45,lon:-1.55}],'lieux');await new Promise(r=>t.oncomplete=r)})()""")
    g.reload();g.wait_for_timeout(3000);g.goto(U+'#/endroits');g.wait_for_timeout(2500);g.screenshot(path='/home/claude/travail/n0.png');g.goto(U+'#/alertes');g.wait_for_timeout(2000);g.evaluate('scrollTo(0,500)');g.wait_for_timeout(400);g.screenshot(path='/home/claude/travail/n1.png')
    print(g.locator('#a-t').count())
    if g.locator('#a-t').count():
        g.click('#a-t');g.wait_for_timeout(6500);print(g.inner_text('#a-t'),g.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.getNotifications()).then(l=>l.map(n=>[n.title,n.tag,n.badge,n.renotify]))"))
    print(er);b.close()
from PIL import Image
o=Image.new('RGB',(824,915));[o.paste(Image.open(f'/home/claude/travail/n{i}.png'),(412*i,0)) for i in(0,1)];o.save('/home/claude/travail/n.png')
