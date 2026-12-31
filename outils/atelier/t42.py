from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':412,'height':915},locale='fr-FR');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));g.goto('http://localhost:8123/');g.wait_for_timeout(5000)
    from PIL import Image
    A=[]
    for k in range(8):
        g.screenshot(path='/tmp/a.png');A.append(Image.open('/tmp/a.png').convert('RGB').resize((206,457)))
        g.click('.fl.d');g.wait_for_timeout(1500)
    o=Image.new('RGB',(206*8,457));[o.paste(a,(206*i,0)) for i,a in enumerate(A)];o.save('/home/claude/travail/car.png');print(er);b.close()
