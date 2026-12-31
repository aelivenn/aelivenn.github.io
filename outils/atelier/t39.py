import sys
from playwright.sync_api import sync_playwright as P
ids=sys.argv[1:]
with P() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':412,'height':915},device_scale_factor=1.3);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
    for k,i in enumerate(ids):
        i,s=(i.split(':')+[''])[:2];g.goto(f'http://localhost:8123/#/e/{i}');g.wait_for_timeout(3500)
        if s:g.evaluate("document.querySelector('[data-n=sci]')?.click()");g.wait_for_timeout(700)
        g.evaluate("document.querySelectorAll('details.suite2').forEach(d=>d.open=true);[...document.querySelectorAll('h2')].find(h=>/reconna/.test(h.textContent))?.scrollIntoView()");g.wait_for_timeout(500);g.screenshot(path=f'/home/claude/travail/tx{k}.png')
    print(er);b.close()
