from playwright.sync_api import sync_playwright as P
import sys
s=open('logo3.svg').read()
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1000,'height':540});i=lambda n,c:f'<div style="width:{n}px;height:{n}px;overflow:hidden;border-radius:{c};display:inline-block;margin:6px">{s}</div>'
    g.set_content('<body style="margin:0;background:#ddd">'+i(512,'0')+i(192,'50%')+i(96,'50%')+i(48,'50%'));g.screenshot(path='vue.png')
    for n,f in((512,'icone-512'),(192,'icone-192'),(512,'icone-masque')):
        g=b.new_page(viewport={'width':n,'height':n});g.set_content(f'<style>body{{margin:0}}svg{{display:block}}</style>{s}');g.screenshot(path=f+'.png')
    b.close()
