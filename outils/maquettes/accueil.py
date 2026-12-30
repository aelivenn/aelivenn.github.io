import json,base64,io,math,datetime as dt,requests
from PIL import Image,ImageEnhance
from playwright.sync_api import sync_playwright
S=requests.Session();A=json.load(open('ah.json'))
def b64(im,w,q=90):
    if im.width>w:im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'JPEG',quality=q);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
net=lambda u:Image.open(io.BytesIO(S.get(u,timeout=60).content)).convert('RGB')
def coucher(d,la=43.405,lo=-1.572):
    n=(d-dt.date(2000,1,1)).days-lo/360;M=math.radians((357.5291+.98560028*n)%360);C=1.9148*math.sin(M)+.02*math.sin(2*M);L=math.radians((math.degrees(M)+C+180+102.9372)%360)
    t=n+.0053*math.sin(M)-.0069*math.sin(2*L);D=math.asin(math.sin(L)*math.sin(math.radians(23.4397)));w=math.degrees(math.acos((math.sin(math.radians(-.833))-math.sin(math.radians(la))*math.sin(D))/(math.cos(math.radians(la))*math.cos(D))))
    h=((t+w/360-.5-math.floor((d-dt.date(2000,1,1)).days))%1)*24+12-12;ut=((t+w/360)%1)*24
    return (ut+12)%24+(2 if 3<d.month<10 or (d.month==10 and d.day<26) else 1)
hm=lambda h:f"{int(h)} h {round(h%1*60):02d}"
K=json.load(open('/home/claude/aelivenn.github.io/donnees/catalogue.json'));P={r[1]:r for r in K['e']}
por=lambda l:b64(net(f"https://inaturalist-open-data.s3.amazonaws.com/photos/{P[l][9][0]}/large.{P[l][9][1]}"),700)
D={'hiver':dict(d=dt.date(2026,12,30),h=13.5,pos='22% 50%',th=[13,14,6],act=('Ours des Pyrénées : 258 indices relevés en octobre et novembre','OFB, réseau Ours brun','De Borce (64) à Mérens-les-Vals (09)'),lec=('Strix aluco','Rapaces nocturnes','La chouette hulotte, à l’oreille'),lieu='Le Portalet, côté aragonais'),
'printemps':dict(d=dt.date(2027,4,15),h=18.25,pos='46% 50%',th=[2,12,9],act=('Au moins 108 ours dans les Pyrénées en 2025','OFB, rapport Ours infos 2025','6 portées et 8 oursons détectés'),lec=('Cyanistes caeruleus','Petits oiseaux des jardins','Mésange bleue ou charbonnière ?'),lieu='Laruns, vallée d’Ossau'),
'ete':dict(d=dt.date(2027,7,10),h=19,pos='50% 30%',th=[3,13,17],act=('Ours des Pyrénées : 685 indices relevés de janvier à juillet','OFB, réseau Ours brun','6 départements, d’Arette à Formiguères'),lec=('Milvus milvus','Rapaces diurnes','Milan royal ou milan noir ?'),lieu='Larrau, Soule'),
'automne':dict(d=dt.date(2026,11,5),h=15.25,pos='72% 50%',th=[12,20,23],act=('L’Écho des Tanières d’août et septembre est paru','OFB, réseau Ours brun','Les ours filmés aux arbres à grattage'),lec=('Grus grus','Grands migrateurs','La grue cendrée, en vol'),lieu='Baztan, côté navarrais')}
I=lambda p:f'<svg viewBox="0 0 24 24">{p}</svg>'
cam=I('<path d="M4 8h3.2L8.8 5.5h6.4L16.8 8H20v11H4Z"/><circle cx="12" cy="13.2" r="3.4"/>');son=I('<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 10.5v3"/>');mic=I('<rect x="9" y="3.5" width="6" height="10.5" rx="3"/><path d="M5.8 11.5a6.2 6.2 0 0 0 12.4 0M12 17.8v2.7"/>')
nav=f'''<nav><a class="on">{I('<path d="M4 11 12 4.5 20 11v8.5h-5.5V14h-5v5.5H4Z"/>')}Accueil</a><a>{I('<circle cx="10.8" cy="10.8" r="6"/><path d="m15.4 15.4 4.6 4.6"/>')}Explorer</a><span class="vif">{cam}<i></i>{mic}</span><a>{I('<path d="M12 6.5C10 5 7 4.8 4 5.3v13c3-.5 6-.3 8 1.2 2-1.5 5-1.7 8-1.2v-13c-3-.5-6-.3-8 1.2Zm0 0v13"/>')}Apprendre</a><a>{I('<path d="M6 4h12v16H6zM9 4v16M12 8.5h3.2"/>')}Carnet</a></nav>'''
def pas():
    o='';n=14
    for i in range(n):
        t=i/(n-1);x=396-392*t+26*math.sin(t*5.4);y=12+150*t+30*math.sin(t*6.2+.6);x2=396-392*(t+.01)+26*math.sin((t+.01)*5.4);y2=12+150*(t+.01)+30*math.sin((t+.01)*6.2+.6)
        a=math.degrees(math.atan2(y2-y,x2-x))+90;c=1 if i%2 else -1;nx,ny=math.cos(math.radians(a)),math.sin(math.radians(a));op=.2+.62*(t**.8)
        f='<path d="M0 1.300c1 0 2.300 1.900 2.500 3.200.2 1.100-.9 1.300-1.600.9-.5-.3-.6-.4-.9-.4s-.4.1-.9.4c-.7.4-1.800.2-1.600-.9.2-1.300 1.500-3.200 2.500-3.200Z"/><ellipse cx="-2.900" cy=".1" rx=".95" ry="1.750" transform="rotate(-10 -2.900 .1)"/><ellipse cx="2.900" cy=".1" rx=".95" ry="1.750" transform="rotate(10 2.900 .1)"/><ellipse cx="-1.200" cy="-3.300" rx=".95" ry="1.900" transform="rotate(4 -1.200 -3.300)"/><ellipse cx="1.200" cy="-3.300" rx=".95" ry="1.900" transform="rotate(-4 1.200 -3.300)"/><path d="M-1-5.700v-.9M1-5.700v-.9M-3.200-2.200l-.2-.8M3.200-2.200l.2-.8" fill="none" style="stroke-width:.35"/>'
        tr=f'translate({x+c*nx*1.6:.1f} {y+c*ny*1.6:.1f}) rotate({a:.0f}) scale(1.32)'
        o+=f'<g opacity="{op:.2f}"><g transform="translate(.7 1)"><g transform="{tr}" fill="#fff" stroke="#fff">{f}</g></g><g transform="{tr}" fill="url(#n)" stroke="#8c9b95">{f}</g></g>'
    return f'<svg class="pas" viewBox="0 0 412 200" style="stroke-width:0"><defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#66796f"/><stop offset="1" stop-color="#a5b5ad"/></linearGradient></defs>{o}</svg>'
CSS=f'''@font-face{{font-family:IS;src:url(data:font/woff2;base64,{base64.b64encode(open('police/package/files/instrument-sans-latin-wght-normal.woff2','rb').read()).decode()});font-weight:400 700}}@font-face{{font-family:IS;font-style:italic;src:url(data:font/woff2;base64,{base64.b64encode(open('police/package/files/instrument-sans-latin-wght-italic.woff2','rb').read()).decode()});font-weight:400 700}}
*{{box-sizing:border-box;margin:0}}body{{width:1040px;height:1080px;background:var(--mur);font:400 17px/1.4 IS;color:var(--e);display:flex;gap:56px;justify-content:center;align-items:center}}
svg{{width:25px;height:25px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;flex:none}}
.t{{position:relative;width:412px;height:915px;border-radius:40px;overflow:hidden;background:var(--f);box-shadow:0 0 0 7px #0d0f0e,0 34px 70px #0006}}
.ph{{height:574px;background:var(--img) var(--pos)/cover;position:relative}}.ph:before{{content:"";position:absolute;inset:0 0 auto;height:120px;background:linear-gradient(#0007,#0000)}}
.h{{position:absolute;inset:26px 20px auto;display:flex;align-items:center;gap:10px;color:#fff}}.h b{{font-size:21px;font-weight:600;letter-spacing:-.01em;margin-right:auto}}.h span{{height:38px;padding:0 15px;border-radius:19px;background:#0b1512a8;display:grid;place-items:center;font-weight:600;font-size:15px}}.h .m{{width:38px;padding:0}}
.cr{{position:absolute;left:20px;bottom:12px;color:#fff;font-size:13px;text-shadow:0 1px 5px #000c}}
.c{{padding:24px 20px 0}}h1{{font-size:37px;line-height:1.04;font-weight:600;letter-spacing:-.028em;text-wrap:balance}}.c p{{margin-top:9px;color:var(--d);font-size:17px}}
.a{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:20px}}.a div{{display:flex;align-items:center;gap:11px;min-height:66px;padding:0 15px;border-radius:16px;background:var(--b);color:var(--sb);font-weight:600;line-height:1.15;font-size:16.5px}}.a div+div{{background:none;color:var(--e);box-shadow:inset 0 0 0 1.5px var(--l)}}
nav{{position:absolute;inset:auto 0 0;height:84px;padding:0 8px 8px;display:grid;grid-template-columns:1fr 1fr 118px 1fr 1fr;align-items:center;background:var(--n);border-top:1px solid var(--l);font-size:12.5px;font-weight:500;color:var(--d)}}nav a{{display:grid;justify-items:center;gap:3px}}nav .on{{color:var(--e);font-weight:600}}.vif{{height:54px;border-radius:27px;background:var(--v);color:var(--sv);display:flex;align-items:center;justify-content:space-evenly}}.vif i{{width:1px;height:26px;background:currentColor;opacity:.35}}
.s{{background:var(--g);color:var(--ge)}}.s .z{{padding:64px 20px 0;position:relative}}.s h2{{font-size:27px;font-weight:600;letter-spacing:-.022em;line-height:1.1}}.s .u{{color:var(--gd);margin-top:5px;font-size:16px}}
.tr{{display:grid;grid-template-columns:1.35fr 1fr;grid-template-rows:112px 112px;gap:6px;margin:16px 0 0}}.tr figure{{position:relative;overflow:hidden;border-radius:12px}}.tr figure:first-child{{grid-row:span 2}}.tr img{{width:100%;height:100%;object-fit:cover;display:block}}.tr figcaption{{position:absolute;inset:auto 0 0;padding:22px 11px 8px;background:linear-gradient(#0000,#000b);color:#fff;font-weight:600;font-size:14.5px;line-height:1.15}}
.li{{display:flex;gap:26px;margin-top:14px;font-size:15px;color:var(--gd)}}.li b{{display:block;font-size:25px;font-weight:600;color:var(--ge);letter-spacing:-.02em;line-height:1.1}}
.ac{{margin-top:22px;padding:17px 0 18px;border-block:1px solid var(--gl)}}.ac h3{{font-size:19px;line-height:1.2;font-weight:600;letter-spacing:-.01em}}.ac p{{font-size:15px;color:var(--gd);margin-top:5px}}
.le{{margin:20px 0 0;display:grid;grid-template-columns:126px 1fr;border-radius:18px;overflow:hidden;background:var(--b2);color:var(--s2);height:138px}}.le img{{width:126px;height:138px;object-fit:cover}}.le div{{padding:15px 16px}}.le h3{{font-size:20px;line-height:1.12;font-weight:600;letter-spacing:-.015em;margin-top:3px}}.le span{{font-size:14.5px;opacity:.85}}
.pas{{position:absolute;left:0;right:0;top:0;width:412px;height:200px;stroke:none}}'''
C={'hiver':'--mur:#cfd6d0;--f:#17352b;--e:#f5f3ea;--d:#b3c5ba;--l:#ffffff2e;--b:#f1ede1;--sb:#17352b;--n:#122b23;--v:#c9995c;--sv:#1d1408;--g:#f2f3ef;--ge:#15291f;--gd:#5a6b61;--gl:#cfd6cf;--b2:#17352b;--s2:#f5f3ea',
'printemps':'--mur:#dfe8cf;--f:#f7f8ee;--e:#1c3018;--d:#566a4c;--l:#1c30182b;--b:#2c6233;--sb:#fff;--n:#fdfef8;--v:#f2c62e;--sv:#2a2100;--g:#f7f8ee;--ge:#1c3018;--gd:#566a4c;--gl:#d5ddc4;--b2:#2c6233;--s2:#fff',
'ete':'--mur:#cddde6;--f:#eef4f7;--e:#12303f;--d:#4c6876;--l:#12303f2b;--b:#1f5c86;--sb:#fff;--n:#f9fcfd;--v:#a8512a;--sv:#fff;--g:#eef4f7;--ge:#12303f;--gd:#4c6876;--gl:#c9d8e0;--b2:#1f5c86;--s2:#fff',
'automne':'--mur:#d9c5ac;--f:#2f2117;--e:#f8eedf;--d:#cdb59b;--l:#ffffff2b;--b:#d98436;--sb:#231405;--n:#271b12;--v:#d98436;--sv:#231405;--g:#f7efe2;--ge:#2f2117;--gd:#78604b;--gl:#dfcfb8;--b2:#4f5a24;--s2:#fbf6e8'}
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1040,'height':1080},device_scale_factor=2)
    for s,o in D.items():
        im=Image.open(f'h_{s}.jpg')
        if s=='hiver':im=ImageEnhance.Brightness(im.point([min(255,int(255*(v/255)**.72)) for v in range(256)]*3)).enhance(1.06);r,gg,bb=im.split();im=Image.merge('RGB',(r.point(lambda v:min(255,int(v*1.07))),gg.point(lambda v:min(255,int(v*1.02))),bb.point(lambda v:int(v*.93))))
        c=coucher(o['d']);re=c-o['h'];H=f"Encore {int(re)}\u00a0h\u00a0{int(re%1*60):02d} de lumière";print(s,hm(c),H)
        th=''.join(f'<figure><img src="{b64(net(A[s][i][2].replace("square","large")),600)}"><figcaption>{A[s][i][0][0].upper()+A[s][i][0][1:]}</figcaption></figure>' for i in o['th'])
        l,ch,ti=o['lec'];a=o['act'];au=im and {'hiver':'Ricardo Ibáñez','printemps':'raimon anglada','ete':'davidcarrier','automne':'Lesuridantar'}[s]
        T=f'''<div class="t"><div class="ph"><div class="h"><b>Aëlivenn</b><span>SOS</span><span class="m">{I('<path d="M5 8h14M5 12h14M5 16h14"/>')}</span></div><div class="cr">{o['lieu']}. Photo : {au}</div></div><div class="c"><h1>{H}</h1><p>Forêt d’Ahetze, coucher du soleil à {hm(c)}</p><div class="a"><div>{cam}Analyser une photo</div><div>{son}Analyser un son</div></div></div>{nav}</div>
<div class="t s">{pas() if s=='hiver' else ''}<div class="z" {'style="padding-top:168px"' if s=='hiver' else ''}><h2>Forêt d’Ahetze</h2><p class="u">Vu autour par d’autres en cette saison</p><div class="tr" {'style="grid-template-rows:88px 88px"' if s=='hiver' else ''}>{th}</div><div class="li"><span><b>248</b>observations</span><span><b>197</b>espèces</span><span><b>0</b>par toi</span></div><div class="ac"><h3>{a[0]}</h3><p>{a[1]}. {a[2]}</p></div><div class="le"><img src="{por(l)}"><div><span>Leçon du jour, {ch.lower()}</span><h3>{ti}</h3></div></div></div>{nav}</div>'''
        g.set_content(f'<style>:root{{{C[s]};--img:url({b64(im,1700,86)});--pos:{o["pos"]}}}{CSS}</style>{T}');g.wait_for_timeout(500);g.screenshot(path=f'Accueil {s}.png')
    b.close()
