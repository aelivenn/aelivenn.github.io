exec(open('coupe2.py').read().split("for i in(49")[0])
for k,i in(('truite',33),('saumon',2),('saumon',3),('saumon',6),('saumon',17),('saumon',25),('saumon',33),('saumon',45)):
    x=D[k][i];a=prend(x)
    if a is None:continue
    m=masque(a);b=m.point(lambda v:255 if v>90 else 0).getbbox() or (0,0)+a.size;x0,y0,x1,y1=b;q=int(max(x1-x0,y1-y0)*.4);a2=a.crop((max(0,x0-q),max(0,y0-q),min(a.width,x1+q),min(a.height,y1+q)));br=a2.copy();m2=masque(a2);a2.putalpha(m2);b=m2.point(lambda v:255 if v>90 else 0).getbbox();c=a2.crop(b);c.save(f'vrai/{k}{i}.png');print(k,i,a.size,c.size,x[2:]);T+=[br,c]
V=Image.new('RGB',(4*460,4*340),(250,248,242))
for q,c in enumerate(T):c=c.copy().convert('RGBA');c.thumbnail((440,320));V.paste(c,(q%4*460+10,q//4*340+10),c)
V.save('vrai/coupes3.jpg',quality=88)
