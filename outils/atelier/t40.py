from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':412,'height':915});g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
    g.goto('http://localhost:8123/#/explorer');g.wait_for_timeout(4000);g.evaluate("[...document.querySelectorAll('h2')].find(h=>/dans l/.test(h.textContent))?.scrollIntoView()");g.wait_for_timeout(2500);g.screenshot(path='/home/claude/travail/co0.png')
    g.goto('http://localhost:8123/#/eau/coraux');g.wait_for_timeout(5000);g.screenshot(path='/home/claude/travail/co1.png');g.click('[data-p="1"]');g.wait_for_timeout(500);g.evaluate("scrollBy(0,1500)");g.wait_for_timeout(2500);g.screenshot(path='/home/claude/travail/co2.png');g.click('.cor >> nth=9');g.wait_for_timeout(5000);g.screenshot(path='/home/claude/travail/co3.png');print(er);b.close()
from PIL import Image
a=[Image.open(f'/home/claude/travail/co{i}.png') for i in range(4)];o=Image.new('RGB',(412*4,915));[o.paste(x,(412*i,0)) for i,x in enumerate(a)];o.save('/home/claude/travail/co.png')
