import math,random
random.seed(11);R=random.uniform
o=[]
def p(d,**k):o.append('<path d="%s" %s/>'%(d,' '.join(f'{a.replace("_","-")}="{b}"' for a,b in k.items())))
def mix(a,b,t):
    a=[int(a[i:i+2],16) for i in(1,3,5)];b=[int(b[i:i+2],16) for i in(1,3,5)];return '#%02x%02x%02x'%tuple(round(x+(y-x)*t) for x,y in zip(a,b))
D='''<defs><linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f4c5c"/><stop offset=".22" stop-color="#4b8790"/><stop offset=".42" stop-color="#a9c2a4"/><stop offset=".55" stop-color="#f3d49c"/><stop offset=".66" stop-color="#f4b272"/></linearGradient>
<radialGradient id="h"><stop offset="0" stop-color="#fff3cf" stop-opacity=".95"/><stop offset=".35" stop-color="#ffe3a3" stop-opacity=".5"/><stop offset="1" stop-color="#ffd48a" stop-opacity="0"/></radialGradient><radialGradient id="l"><stop offset="0" stop-color="#fff2a0" stop-opacity=".8"/><stop offset="1" stop-color="#ffe98a" stop-opacity="0"/></radialGradient>
<radialGradient id="s"><stop offset="0" stop-color="#fffbe8"/><stop offset="1" stop-color="#ffe9ae"/></radialGradient>
<linearGradient id="e" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9cf9c"/><stop offset=".4" stop-color="#8fbdb4"/><stop offset="1" stop-color="#2f6f78"/></linearGradient>
<linearGradient id="k1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8aa99a"/><stop offset="1" stop-color="#5f8d7c"/></linearGradient><linearGradient id="k2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f7f69"/><stop offset="1" stop-color="#2d5d49"/></linearGradient><linearGradient id="k3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a6b49"/><stop offset=".4" stop-color="#27523b"/><stop offset="1" stop-color="#12301f"/></linearGradient>
<linearGradient id="r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ec9250"/><stop offset=".55" stop-color="#cf6a2d"/><stop offset="1" stop-color="#8e411b"/></linearGradient><linearGradient id="hi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d4d86"/><stop offset="1" stop-color="#0f1b36"/></linearGradient>
<linearGradient id="ve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset=".6" stop-color="#f3e6cd"/><stop offset="1" stop-color="#cbb28c"/></linearGradient><filter id="br" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="7"/></filter><filter id="fl2"><feGaussianBlur stdDeviation="1.2"/></filter><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f8a86"/><stop offset=".5" stop-color="#c9d9d2"/><stop offset="1" stop-color="#f7f3e6"/></linearGradient><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6fb4f2"/><stop offset="1" stop-color="#1f56b8"/></linearGradient><filter id="fl"><feGaussianBlur stdDeviation="5"/></filter></defs>'''
o.append(D+'<rect width="512" height="512" fill="url(#c)"/>')
# nuages fins
for x,y,w in((60,120,90),(330,86,120),(410,214,80),(20,204,70),(300,238,90)):
    for k in range(4):o.append(f'<ellipse cx="{x+R(0,w):.0f}" cy="{y+R(-4,5):.0f}" rx="{R(24,52):.0f}" ry="{R(1.6,3.6):.1f}" fill="#fff0d2" opacity="{R(.14,.3):.2f}"/>')
o.append('<circle cx="122" cy="266" r="128" fill="url(#h)"/><circle cx="122" cy="270" r="30" fill="url(#s)"/>')
# collines lointaines, lisière de petits sapins
p('M0 312C50 282 92 296 140 306S230 286 290 298 400 276 440 290 500 300 512 294V420H0Z',fill='url(#k1)')
o.append('<g filter="url(#fl2)">')
p('M0 332C60 312 130 324 190 328S330 310 390 318 480 326 512 316V430H0Z',fill='url(#k2)')
def petit(x,y,h,c):
    d=f'M{x:.1f} {y-h:.1f}'
    for k in range(1,5):w=h*.085*k+.6;yy=y-h+h*k/4.4;d+=f'L{x+w:.1f} {yy:.1f}L{x+w*.45:.1f} {yy-.6:.1f}'
    d+=f'L{x-w*.45:.1f} {yy-.6:.1f}'
    for k in range(4,0,-1):w=h*.085*k+.6;yy=y-h+h*k/4.4;d+=f'L{x-w:.1f} {yy:.1f}L{x-w*.4:.1f} {yy-h/6:.1f}'
    p(d+'Z',fill=c)
for x in range(-4,520,6):
    if 80<x<168:continue
    petit(x+R(-3,3),(330 if x<200 else 322)+R(-1,5),R(10,30),mix('#4f7f69','#396a55',R(0,1)))
o.append('</g>')
for k in range(9):o.append(f'<ellipse cx="{R(0,512):.0f}" cy="{R(322,346):.0f}" rx="{R(50,120):.0f}" ry="{R(3,8):.0f}" fill="#fbe6bd" opacity="{R(.12,.3):.2f}" filter="url(#br)"/>')
for k in range(9):
    a=math.radians(-160+k*38);o.append(f'<path d="M122 270L{122+math.cos(a-.05)*330:.0f} {270+math.sin(a-.05)*330:.0f} {122+math.cos(a+.05)*330:.0f} {270+math.sin(a+.05)*330:.0f}Z" fill="#fff0c4" opacity=".07" filter="url(#br)"/>')
p('M0 352C90 332 170 338 256 342S430 332 512 346V512H0Z',fill='url(#k3)')
# étang et reflets
o.append('<ellipse cx="320" cy="386" rx="107" ry="28" fill="#1f4a35"/><ellipse cx="320" cy="384" rx="104" ry="26" fill="url(#e)"/><clipPath id="q"><ellipse cx="320" cy="384" rx="104" ry="26"/></clipPath><g clip-path="url(#q)">')
p('M222 362 258 420 280 372Z',fill='#1d4a3b',opacity='.45')
for k in range(46):
    y=R(362,409);x=R(220,410);w=R(6,26);p(f'M{x:.0f} {y:.0f}q{w/2:.0f} {R(-1.5,1.5):.1f} {w:.0f} 0',stroke=random.choice(['#f7e3b5','#d8ebe2','#2b6670','#4f9296']),stroke_width=f'{R(.7,1.7):.1f}',opacity=f'{R(.35,.8):.2f}',fill='none',stroke_linecap='round')
for r in(9,17,27):o.append(f'<ellipse cx="318" cy="374" rx="{r*1.5}" ry="{r*.38:.1f}" fill="none" stroke="#f4fbf6" stroke-width="1.3" opacity="{.85-r*.02:.2f}"/>')
o.append('</g>')
o.append('<ellipse cx="262" cy="366" rx="74" ry="8" fill="#071a10" opacity=".5" filter="url(#br)"/><ellipse cx="428" cy="359" rx="46" ry="6" fill="#071a10" opacity=".55" filter="url(#br)"/>')
# sapin : tronc puis branches chargées d'aiguilles, du bas vers le haut
cx=232;H0,H1=82,346
p('M223 366C228 340 229 300 230 240H234C236 300 238 340 245 366Q234 371 223 366Z',fill='#4b3222')
for k in range(12):x=R(226,242);p(f'M{x:.0f} {R(336,346):.0f}q{R(-1,1):.1f} 9 {R(-1.5,1.5):.1f} {R(12,20):.0f}',stroke=random.choice(['#6d4a31','#2f1e14']),stroke_width='1.3',fill='none')
N=19
p(f'M{cx} {H0+8}L{cx-62} {H1-18}Q{cx} {H1-4} {cx+62} {H1-18}Z',fill='#0f3022')
for i in range(N):
    t=1-i/(N-1);y=H0+14+(H1-H0-36)*t;w=(8+94*t**.95)*(1.06 if i%2 else .84)*R(.95,1.05)
    for cote in(-1,1):
        for nap in range(3):
            L=w*(1,.8,.55)[nap]*R(.9,1.05);a0=y-R(1,4)-nap*3;ch=L*R(.3,.42);x1=cx+cote*L;y1=a0+ch
            qx=cx+cote*L*.5;qy=a0+ch*.25
            lum=(.62 if cote<0 else .3)+.18*(1-t)  # le soleil est à gauche
            base=mix('#0f3324','#2c6b49',lum);p(f'M{cx} {a0:.1f}Q{qx:.1f} {qy:.1f} {x1:.1f} {y1:.1f}',stroke=mix('#0f3324','#3a2a1c',.3),stroke_width='1.8',fill='none')
            n=int(L*1.15)+5
            for j in range(n):
                u=(j+.5)/n;bx=(1-u)**2*cx+2*u*(1-u)*qx+u*u*x1;by=(1-u)**2*a0+2*u*(1-u)*qy+u*u*y1;l=R(5,10)*(1-.35*u)*(1 if t>.12 else .7)
                for s in(1,-1):
                    ang=math.atan2(ch*.9,cote*L)+s*R(.5,1.05)*(1 if cote>0 else -1);ex=bx+math.cos(ang)*l;ey=by+math.sin(ang)*l+R(.5,2.4)
                    hl=R(0,1);c=mix(base,'#8fc28a' if cote<0 else '#5fa57c',hl**2.4*.75);o.append(f'<path d="M{bx:.1f} {by:.1f}L{ex:.1f} {ey:.1f}" stroke="{c}" stroke-width="{R(1.1,1.9):.1f}" stroke-linecap="round"/>')
for k in range(9):p(f'M{cx} {H0+6+k*2.4:.1f}l{(-1)**k*(1.5+k*.9):.1f} {3+k*.3:.1f}',stroke='#2f7350',stroke_width='1.6',stroke_linecap='round')
p(f'M{cx} {H0-4}V{H0+26}',stroke='#2a6446',stroke_width='2.2',stroke_linecap='round')
# hirondelle rustique vue de dessous : gorge rousse, calotte bleue, ventre crème, ailes en pointe, longs filets
o.append('<g transform="translate(366 150) rotate(-148) scale(.72)">')
def aile(s):
    # bord d'attaque au poignet puis pointe loin en arrière
    p(f'M10 {s*9}C20 {s*17} 25 {s*27} 22 {s*37}C8 {s*52} -22 {s*70} -58 {s*92}C-49 {s*70} -38 {s*53} -26 {s*40}C-23 {s*30} -26 {s*21} -34 {s*12}C-20 {s*7} -4 {s*6} 10 {s*9}Z',fill='#33343c')
    p(f'M10 {s*9}C20 {s*17} 25 {s*27} 22 {s*37}C16 {s*42} 8 {s*46} 1 {s*49}C3 {s*38} 0 {s*28} -8 {s*22}C-14 {s*18} -22 {s*15} -30 {s*12}C-16 {s*7} -2 {s*6} 10 {s*9}Z',fill='#e6d3b4')
    p(f'M10 {s*9}C20 {s*17} 25 {s*27} 22 {s*37}L16 {s*41}C18 {s*29} 14 {s*20} 4 {s*12}Z',fill='#f6ead2')
    for k in range(9):
        t=k/8;x0=-2-24*(1-t)+2*t;y0=s*(16+32*t);x1=-31-27*t;y1=s*(18+(92-18)*t**.9);p(f'M{x0:.1f} {y0:.1f}Q{(x0+x1)/2-1:.1f} {(y0+y1)/2-s*3:.1f} {x1:.1f} {y1:.1f}',stroke=random.choice(['#6b6c78','#555662','#1c1d25']),stroke_width='1',fill='none',opacity='.8')
    p(f'M22 {s*37}C8 {s*52} -22 {s*70} -58 {s*92}',stroke='#15161d',stroke_width='1.6',fill='none',stroke_linecap='round')
aile(1);aile(-1)
for q in(1,-1):
    p(f'M-34 {q*3}C-52 {q*5} -70 {q*9} -112 {q*20}C-74 {q*15} -56 {q*13} -34 {q*10}Z',fill='#23242d');p(f'M-38 {q*4}C-48 {q*5} -56 {q*7} -64 {q*9}L-54 {q*9.5}C-48 {q*8} -42 {q*7} -36 {q*7}Z',fill='#f4eddc')
p('M28 0C26 9 16 12 2 12-16 12-32 8-46 0-32-8-16-12 2-12 16-12 26-9 28 0Z',fill='url(#ve)')
for k in range(16):x=R(-34,14);y=R(-8,8);p(f'M{x:.1f} {y:.1f}q-4 {R(-.6,.6):.1f} -8 {-y*.12:.1f}',stroke='#cdb893',stroke_width='.8',fill='none',opacity='.6')
p('M22-9.5C32-12 41-9 45-3L52 .4 45 3C41 9 32 12 22 9.5 25 3 25-3 22-9.5Z',fill='#1d3f8f');p('M23-9C20-3 20 3 23 9.4 27 5 28-4 23-9Z',fill='#131f45');p('M30-6C38-7 43-4 46 .5 42 6 36 8.6 29 8 27 3 27-2 30-6Z',fill='#b4502a');p('M45-1.2 53 .6 45 1.8Z',fill='#0d0f16')
o.append('<circle cx="38.5" cy="-5.4" r="1.7" fill="#0a0c12"/><circle cx="39" cy="-5.9" r=".5" fill="#fff"/></g>')
# papillon
o.append('<g transform="translate(150 166) rotate(-22) scale(.4)">')
for s in(1,-1):
    f=lambda d:''.join(d);o.append(f'<g transform="scale({s} 1)">');p('M2 4 10-14 26-32 46-42 52-34 47-18 45-2 30 7 4 10Z',fill='#14284e');p('M5 3 13-13 28-28 42-35 42-18 39-5 27 3Z',fill='url(#b)');p('M3 10 27 11 38 20 33 31 35 46 22 39 9 27Z',fill='#14284e');p('M6 12 25 14 32 21 27 30 20 34 10 25Z',fill='url(#b)')
    for a,b in((40,-3),(43,-14),(45,-26)):o.append(f'<circle cx="{a+3}" cy="{b}" r="1.8" fill="#fff"/>')
    p('M6 2 34-26M8 4 38-10M8 14 27 26',stroke='#14284e',stroke_width='1.6',fill='none');o.append('</g>')
p('M0-10V30',stroke='#0d1830',stroke_width='5.5',stroke_linecap='round');p('M0-10-11-32M0-10 11-32',stroke='#0d1830',stroke_width='2.4',stroke_linecap='round',fill='none');o.append('</g>')
# herbe
def herbe(x,y,h,c1,c2,n):
    for k in range(n):
        a=R(-.5,.5);l=h*R(.55,1.1);X=x+R(-9,9);p(f'M{X:.1f} {y+R(-1,2):.1f}q{a*l*.2:.1f} {-l*.6:.1f} {a*l:.1f} {-l:.1f}',stroke=mix(c1,c2,R(0,1)),stroke_width=f'{R(1,2):.1f}',fill='none',stroke_linecap='round')
for k in range(120):
    x=R(0,512);y=R(352,378)
    if ((x-320)/112)**2+((y-385)/32)**2<1.05:continue
    herbe(x,y,R(6,11),'#3b7a50','#8db36d',3)
# champignons (petits)
for x,y,s in((132,382,.36),(147,386,.25),(120,387,.2)):
    o.append(f'<g transform="translate({x} {y}) scale({s})">');p('M-8 0C-7 14-9 26-12 33Q0 38 12 33C9 26 7 14 8 0Z',fill='#efe4cb');p('M3 2C2 14 4 26 7 34L12 33C9 26 7 14 8 0Z',fill='#bfae8c');p('M-36 5C-34-22-18-35 0-35S34-22 36 5C20 12-20 12-36 5Z',fill='#cf3f27');p('M8-34C26-28 34-14 36 5 30 8 24 9 18 9 24-8 20-22 8-34Z',fill='#8e2518')
    for a,b,r in((-18,-10,5),(2,-22,5.5),(14,-4,4),(-4,-3,3.4),(-8,-27,3)):o.append(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fbf2df"/>')
    o.append('</g>')
# poisson qui saute
o.append('<g transform="translate(316 338) rotate(-56) scale(.66)">')
p('M38 0C28-14 4-18-20-5L-42-19Q-35-8-36 0-35 8-42 19L-20 5C4 16 28 12 38 0Z',fill='url(#f)');p('M-6-13 8-23 14-13ZM-2 12 4 21 12 11Z',fill='#7fa29b');p('M24-9Q18 0 24 8',stroke='#54766f',stroke_width='1.6',fill='none')
for k in range(26):o.append(f'<circle cx="{R(-16,20):.0f}" cy="{R(-10,1):.0f}" r="{R(.8,1.6):.1f}" fill="{random.choice(["#33524c","#b5533a"])}" opacity=".75"/>')
o.append('<circle cx="29" cy="-2.5" r="2.9" fill="#fdf6df"/><circle cx="29.4" cy="-2.5" r="1.8" fill="#101a18"/>');o.append('</g>')
for k in range(16):o.append(f'<circle cx="{306+R(-18,18):.0f}" cy="{364-abs(R(0,1))**1.5*26:.0f}" r="{R(.8,2.1):.1f}" fill="#f3fbf7" opacity=".9"/>')
for a in(-14,-7,8,16):p(f'M{306+a*.4:.0f} 374q{a*.4:.1f} -9 {a*.9:.1f} -11',stroke='#eef8f3',stroke_width='1.8',fill='none',stroke_linecap='round')
# renard assis, tourné vers l'eau
o.append('<g transform="translate(402 304) scale(.92)">')
p('M10 60C2 60 0 54 6 50 24 44 36 40 44 26 50 14 62 16 66 28 70 44 60 58 42 62 30 64 20 62 10 60Z',fill='url(#r)');p('M46 22C52 14 63 17 66 28 69 38 66 47 60 53 60 42 56 30 46 22Z',fill='#f3e6cf')
p('M-12-20C-4-22 6-14 13-3 23 12 29 30 27 46 26 54 22 59 16 60H-4C-8 42-14 22-16 4-17-6-16-14-12-20Z',fill='url(#r)')
p('M10 26C22 24 30 34 28 47 26 56 20 60 8 60 2 60-1 58 0 55 8 52 4 40 10 26Z',fill='#c9692f');p('M10 26C6 36 8 46 4 53',stroke='#8a431c',stroke_width='1.4',fill='none')
p('M-14-14C-18-2-16 12-11 26-9 34-6 42-4 50-1 36 0 18-3 4-5-5-9-11-14-14Z',fill='#f3e6cf')
p('M-13 22C-14 36-14 48-15 57-17 60-12 61-7 60-5 50-3 40-3 30Z',fill='#b65a28');p('M-14 40C-14 48-14 53-15 57-17 60-12 61-7 60-6 54-5 48-4 42Z',fill='#22130d')
p('M-4 24C-5 38-4 50-5 58-6 61 0 61 4 60 5 50 5 38 6 28Z',fill='#c76a33');p('M-4 42C-4 50-4 55-5 58-6 61 0 61 4 60 5 54 5 48 5 42Z',fill='#2a1710')
p('M-47-17C-41-20-35-23-31-26-29-31-27-35-26-37L-27-54C-22-50-17-44-14-38-11-38-8-37-6-36L3-49C5-42 5-34 3-27 5-20 2-11-5-7-13-3-21-6-28-10-35-11-42-12-47-15Z',fill='url(#r)')
p('M-47-16C-41-15-36-16-31-16-26-13-22-7-14-4-20-4-24-7-28-10-35-11-42-12-47-15ZM-14-4C-8-4-3-7 1-13-3-12-8-10-14-4Z',fill='#f7ecd8');p('M-25-49-24.5-37C-22-39-20-40-18-40-20-44-22-47-25-49ZM1.6-44-6-35C-4-33-2-31-.5-29 1.5-34 2-39 1.6-44Z',fill='#241510');p('M-27-54C-25-52-23-50-21-47L-24-45ZM3-49 1.6-44-1-42Z',fill='#150c08')
p('M-31-26C-26-28-22-28-19-26-23-24-27-22-30-19Z',fill='#8a431c',opacity='.5')
o.append('<ellipse cx="-46.4" cy="-16.8" rx="2.5" ry="2" fill="#120b08"/><path d="M-27-24.5Q-23.5-27.5-20-24.5-23.5-22.4-27-24.5Z" fill="#130c07"/><circle cx="-23.6" cy="-25" r="1.3" fill="#c98a2c"/><circle cx="-23.6" cy="-25" r=".8" fill="#0a0604"/><circle cx="-24.1" cy="-25.5" r=".35" fill="#fff"/>')
def poil(n,zone,cs,dx,dy):
    for k in range(n):
        x,y=R(zone[0],zone[2]),R(zone[1],zone[3]);p(f'M{x:.1f} {y:.1f}q{R(*dx)/2:.1f} {R(*dy)*.6:.1f} {R(*dx):.1f} {R(*dy):.1f}',stroke=random.choice(cs),stroke_width=f'{R(.5,1):.1f}',opacity=f'{R(.35,.75):.2f}',fill='none',stroke_linecap='round')
RX=['#f4b57d','#a64f20','#e58b4a','#7c3714','#ffd0a0']
poil(150,(-10,-14,18,20),RX,(1,3),(3,7));poil(120,(2,14,25,52),RX,(0,2.5),(3,7));poil(150,(20,34,60,58),RX,(-6,-2),(-1,2));poil(80,(-24,-34,0,-14),RX,(1.5,4),(-.5,1.5));poil(60,(-15,-10,-3,34),['#fffaf0','#cdb996','#e8d8ba'],(-1,1.5),(3,7));poil(40,(52,22,65,46),['#fffaf0','#d8c6a4'],(-4,0),(2,5))
p('M-12-20C-15-13-17-5-16 4',stroke='#ffe0b4',stroke_width='1.3',opacity='.8',fill='none');p('M-26-37C-27-34-29-29-31-26-36-22-41-20-46-18',stroke='#ffd9a8',stroke_width='1',opacity='.8',fill='none')
o.append('</g>')
# roseaux, herbes de devant
for x in(216,224,424):
    h=R(34,52);b=R(-5,5);p(f'M{x} {R(396,402):.0f}q{b*.3:.1f} {-h*.6:.0f} {b:.1f} {-h:.0f}',stroke='#5c8a4f',stroke_width='2',fill='none',stroke_linecap='round');None
for k in range(260):
    x=R(-5,517);y=R(405,512)
    if ((x-320)/114)**2+((y-385)/34)**2<1.05:continue
    d=(y-400)/112;herbe(x,y,R(9,16)*(1+d*.7),mix('#2f6a45','#123222',d),mix('#7fae66','#2f6a45',d),3)
for k in range(34):
    x=R(10,500);y=R(408,500);c=random.choice(['#fbf2df','#f2c14e','#c9b3ea']);o.append(''.join(f'<circle cx="{x+1.7*math.cos(a):.1f}" cy="{y+1.7*math.sin(a):.1f}" r="1.5" fill="{c}"/>' for a in(0,1.57,3.14,4.71))+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.1" fill="#d98b1f"/>')
# lucioles
for x,y,k in((92,410,1),(188,428,1.2),(256,454,.9),(352,440,1.15),(452,418,1),(176,352,.7),(416,456,.8),(118,452,.9),(66,356,.7),(464,352,.7),(308,474,.7),(286,336,.5),(212,470,.6)):o.append(f'<circle cx="{x}" cy="{y}" r="{14*k:.1f}" fill="url(#l)"/><circle cx="{x}" cy="{y}" r="{2.6*k:.1f}" fill="#fffbd6"/>')
open('logo4.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'+''.join(o)+'</svg>')
