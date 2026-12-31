from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':412,'height':1500},locale='fr-FR');E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto('http://localhost:8123/#/actus');g.wait_for_timeout(3000);print(g.eval_on_selector_all('#af button','l=>l.map(x=>x.textContent)'));g.click('#af button:has-text("Participer")');g.wait_for_timeout(400);print(g.locator('.actu').count(),g.eval_on_selector_all('.actu h2','l=>l.map(x=>x.textContent)'),E);g.screenshot(path='/home/claude/travail/s.png');b.close()
