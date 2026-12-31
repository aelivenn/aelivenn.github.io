# Grand test : ouvre chaque écran et appuie sur tout, un bouton à la fois, avec un carnet déjà rempli. Note erreurs, textes cassés et boutons sans effet.
import json,sys,time,re,os,shutil
from playwright.sync_api import sync_playwright as P
U='http://localhost:8123/';OUT=open('/home/claude/travail/grand.txt','a')
def dit(*a):s=' '.join(map(str,a));print(s,flush=True);OUT.write(s+'\n');OUT.flush()
R=sys.argv[1:] or ['','explorer','section/oiseaux','groupe/Aves','groupe/Plantae','section/rapaces-nuit','e/19898','e/42069','e/47219','carnet','outils','sources','hors','ciel','plus','lieux','apprendre','apprendre/jardins','jeux','apprendre/photo-tout.Aves','apprendre/indice','actus','carte','proteges','traces','traces/plume','balade','croiser','aube','album','herbier','quete','garder','endroits','alertes','eau/poissons','eau/insectes','eau/coraux','coin','meteo','meteo/jours','meteo/ciel','meteo/mer','bilan','aider','o/a']
SEED="""(async()=>{const d=await new Promise(r=>{const q=indexedDB.open('aelivenn');q.onsuccess=()=>r(q.result)});const t=d.transaction(['obs','reglages'],'readwrite'),o=t.objectStore('obs'),s=t.objectStore('reglages');[['a',13094,'Erithacus rubecula','Rougegorge familier',43.41,-1.57,'Forêt d’Ahetze'],['b',19898,'Strix aluco','Chouette hulotte',43.44,-1.59,'Parc de Bidart'],['c',42069,'Vulpes vulpes','Renard roux',43.45,-1.55,'Lac de Mouriscot']].forEach(([i,e,l,f,a,n,m],k)=>o.put({id:i,d:Date.now()-k*864e5*20,lieu:{nom:m,lat:a,lon:n},e:{i:e,l,f},sur:true,photos:[],sons:[],note:'essai'}));s.put([{nom:'Forêt d’Ahetze',lat:43.41,lon:-1.57},{nom:'Parc de Bidart',lat:43.44,lon:-1.59}],'lieux');s.put({nom:'Forêt d’Ahetze',lat:43.405,lon:-1.572},'balade');await new Promise(r=>t.oncomplete=r)})()"""
Q="a[href],button,summary,label,select,input:not([type=file]):not([type=hidden]),[role=button],[role=switch],[data-n],[data-ph]"
LISTE="""q=>[...document.querySelectorAll('#vue '+q.split(',').join(',#vue ')+',#haut a,#haut button')].map((e,i)=>{const r=e.getBoundingClientRect(),v=r.width>2&&r.height>2&&getComputedStyle(e).visibility!='hidden'&&!e.disabled;e.dataset.gt=i;return {i,v,t:e.tagName,h:e.getAttribute('href')||'',x:(e.innerText||e.getAttribute('aria-label')||e.placeholder||e.id||e.className||'').trim().replace(/\\s+/g,' ').slice(0,46),c:e.className+'|'+Object.keys(e.dataset).filter(k=>k!='gt').join(),p:r.height>0&&r.height<30&&e.tagName=='BUTTON'?Math.round(r.height):0}})"""
CASSE=re.compile(r'\bundefined\b|\bNaN\b|\[object|\bnull\b|Infinity|Cette page n.a pas pu')
with P() as p:
    b=p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
    def neuf():
        c=b.new_context(viewport={'width':412,'height':915},is_mobile=True,has_touch=True,locale='fr-FR',timezone_id='Europe/Paris',permissions=['microphone','camera','geolocation'],geolocation={'latitude':43.44,'longitude':-1.59});g=c.new_page();g.E=[];g.on('pageerror',lambda e:g.E.append('PAGE '+str(e)[:220]));g.on('console',lambda m:g.E.append('CONSOLE '+m.text[:220]) if m.type=='error' and 'Failed to load resource' not in m.text and 'ERR_' not in m.text and 'Fetch' not in m.text else None);g.on('dialog',lambda d:d.dismiss());g.goto(U);g.wait_for_timeout(2500);g.evaluate(SEED);g.reload();g.wait_for_timeout(2000);return c,g
    c,g=neuf()
    for r in R:
        t0=time.time()
        def ouvre():
            g.goto('about:blank');g.goto(U+'#/'+r);g.wait_for_timeout(1500 if r[:2]!='e/' else 2500)
        try:
            ouvre();tx=g.inner_text('body');L=g.evaluate(LISTE,Q);larg=g.evaluate("document.documentElement.scrollWidth")
        except Exception as x:dit('!!',r,'ne s’ouvre pas',str(x)[:150]);c.close();c,g=neuf();continue
        pb=[m for m in set(CASSE.findall(tx))];dit(f'== {r or "accueil"} : {len(L)} éléments, largeur {larg}',pb,g.E);g.E.clear();vu={};n=0
        for e in L:
            cle=(e['t'],e['c']) if e['c'].strip('|') else (e['t'],e['x'])
            if not e['v'] or vu.get(cle,0)>=2 or e['h'].startswith(('http','tel:','mailto')):continue
            vu[cle]=vu.get(cle,0)+1;n+=1
            if n>45:break
            try:
                ouvre();g.evaluate(LISTE,Q);av=g.evaluate("location.href+document.body.innerHTML.length+'|'+[...document.querySelectorAll('input')].map(i=>i.checked+i.value).join()+document.documentElement.outerHTML.length");g.E.clear();z=g.locator(f'[data-gt="{e["i"]}"]').first
                if z.count()==0:continue
                z.scroll_into_view_if_needed(timeout=1500);z.click(timeout=2500,no_wait_after=True);g.wait_for_timeout(700);ap=g.evaluate("location.href+document.body.innerHTML.length+'|'+[...document.querySelectorAll('input')].map(i=>i.checked+i.value).join()+document.documentElement.outerHTML.length");tx=g.inner_text('body');q=[m for m in set(CASSE.findall(tx))]
                if g.E or q:dit('  ✗',e['t'],repr(e['x']),e['c'],q,g.E[:2])
                elif av==ap and e['t'] not in('INPUT','LABEL','SELECT'):dit('  ? sans effet visible',e['t'],repr(e['x']),e['c'],e['h'])
            except Exception as x:
                m=str(x).split('\n')[0][:110]+' '+(' '.join(l.strip() for l in str(x).split('\n') if 'intercepts' in l)[:160]);dit('  ~',e['t'],repr(e['x']),e['c'],m)
                if 'closed' in m or 'crash' in m:c.close();c,g=neuf()
            g.E.clear()
        dit(f'   {n} essais, {time.time()-t0:.0f} s')
    dit('FINI');b.close()
