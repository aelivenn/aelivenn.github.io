import os,sys,json;sys.path.insert(0,'/home/claude/travail')
from playwright.sync_api import sync_playwright
W='/home/claude/travail/';U='http://localhost:8123/'
G="(k=>new Promise(r=>{const q=indexedDB.open('aelivenn');q.onsuccess=()=>{const s=q.result.transaction('reglages').objectStore('reglages').getAll(IDBKeyRange.bound('coin:','coin:~'));s.onsuccess=()=>r(s.result.map(c=>[c.nom,c.ph.length,c.ph.map(p=>p.b.size+p.b.type)]))}}))()"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture='+W+'film/film.mjpeg']);c=b.new_context(permissions=['camera'],locale='fr-FR',accept_downloads=True);g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
    g.goto(U+'#/coin');g.wait_for_timeout(3000);g.click('#k-n');g.wait_for_timeout(2500);g.click('#ap-o');g.wait_for_timeout(2500);g.fill('#k-no','Essai');g.press('#k-no','Tab');g.wait_for_timeout(500);print(g.evaluate(G))
    g.goto(U+'#/'+sys.argv[1]);g.wait_for_timeout(1500)
    with g.expect_download() as d:g.click('#g-f')
    d.value.save_as(W+'copie.json');json.load(open(W+'copie.json'));print('copie ok',os.path.getsize(W+'copie.json'));c.close()
    c=b.new_context(locale='fr-FR');g=c.new_page();g.on('pageerror',lambda e:E.append(str(e)));g.goto(U+'#/'+sys.argv[1]);g.wait_for_timeout(3000)
    g.set_input_files('input[type=file]',W+'copie.json');g.wait_for_timeout(3000);print('remis',g.evaluate(G),E);b.close()
