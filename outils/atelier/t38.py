from playwright.sync_api import sync_playwright
U='http://localhost:8123/'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':412,'height':1200},locale='fr-FR');E=[];g.on('pageerror',lambda e:E.append(str(e)))
    f=lambda q='.liste li':g.eval_on_selector_all(q,"l=>l.slice(0,4).map(x=>x.querySelector('b').textContent+' | '+[...x.querySelectorAll('.petit')].pop()?.textContent)")
    g.goto(U+'#/explorer');g.wait_for_timeout(3500);g.click('[data-tri=desc]');g.wait_for_timeout(700);print(f());g.click('[data-tri=asc]');g.wait_for_timeout(700);print(f());g.screenshot(path='/home/claude/travail/s.png')
    g.goto(U+'#/groupe/Mammalia');g.wait_for_timeout(1500);print('mamm asc',f());g.click('[data-tri=asc]');g.wait_for_timeout(700);print('cartes',g.locator('.secs a').count());g.click('[data-tri=desc]');g.wait_for_timeout(600);print(f());g.click('[data-p="1"]');g.wait_for_timeout(1500);print('France',f());g.goto(U+'#/section/rapaces-nuit');g.wait_for_timeout(1500);print(g.inner_text('#nb'),f(),E);b.close()
