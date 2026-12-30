import gzip,bz2,lzma,struct,math
NA=-2147483648
def ouvrir(f):
    b=open(f,'rb').read()
    b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else bz2.decompress(b) if b[:3]==b'BZh' else lzma.decompress(b) if b[:6]==b'\xfd7zXZ\0' else b
    assert b[:5] in(b'RDX2\n',b'RDX3\n'),b[:8]; p=[7]
    def I():
        v=struct.unpack_from('>i',b,p[0])[0];p[0]+=4;return v
    v=I();I();I()
    if v==3: n=I();p[0]+=n
    refs=[]
    def item():
        fl=I();t=fl&255;obj=fl&0x100;at=fl&0x200;tg=fl&0x400
        if t==254 or t==253 or t==242 or t==241 or t==251 or t==252: return None
        if t==255:
            i=fl>>8; i=i if i else I(); return refs[i-1]
        if t==1: s=item(); refs.append(s); return s
        if t==9:
            n=I()
            if n==-1: return None
            s=b[p[0]:p[0]+n];p[0]+=n
            try: return s.decode('utf8')
            except: return s.decode('latin1')
        if t in(2,6,5,17,3):
            a=item() if at else None; k=item() if tg else None; car=item(); cdr=item()
            r=[(k,car)]; r+=cdr if isinstance(cdr,list) else []; return r
        if t==4: I(); refs.append('env'); [item() for _ in range(4)]; return 'env'
        def L():
            n=I()
            return n if n!=-1 else (I()<<32)+I()
        if t in(10,13): n=L(); r=[None if x==NA else x for x in struct.unpack_from('>%di'%n,b,p[0])];p[0]+=4*n
        elif t==14: n=L(); r=[None if x!=x else x for x in struct.unpack_from('>%dd'%n,b,p[0])];p[0]+=8*n
        elif t==16: r=[item() for _ in range(L())]
        elif t in(19,20): r=[item() for _ in range(L())]
        elif t==238:
            info=item();st=item();item();n=info[0][1]
            if n in('compact_intseq',): c=st;return [int(c[1]+i*c[2]) for i in range(int(c[0]))]
            if n=='compact_realseq': return [st[1]+i*st[2] for i in range(int(st[0]))]
            if n.startswith('wrap_'): return st[0]
            if n=='deferred_string': return [None if x is None else str(x) for x in st[0][1]]
            raise Exception(n)
        elif t==24: n=I(); r=b[p[0]:p[0]+n];p[0]+=n
        else: raise Exception('type %d @%d'%(t,p[0]))
        if at:
            A=dict((k,v) for k,v in item() or [])
            if t==19 and 'names' in A: return dict(zip(A['names'],r))
            if 'levels' in A: return [None if x is None else A['levels'][x-1] for x in r]
        return r
    return dict(item())
