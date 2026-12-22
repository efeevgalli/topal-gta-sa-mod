import struct,numpy as np,sys
def rd(f):
    b=open(f,'rb').read(); G=[]
    def walk(o,e):
        while o+12<=e:
            t,s,v=struct.unpack_from('<III',b,o)
            if t==0 and s==0: return
            if t==0xF:
                p=o+12; st=p+12; fl,nt,nv,nm=struct.unpack_from('<IIII',b,st); q=st+16; ntex=(fl>>16)&255 or (2 if fl&0x80 else 1 if fl&4 else 0); C=None; U=None
                if fl&8: C=np.frombuffer(b,'u1',nv*4,q).reshape(-1,4); q+=nv*4
                if ntex: U=np.frombuffer(b,'<f4',nv*2,q).reshape(-1,2); q+=nv*8*ntex
                T=np.frombuffer(b,'<u2',nt*4,q).reshape(-1,4); q+=nt*8+24; V=np.frombuffer(b,'<f4',nv*3,q).reshape(-1,3); q+=nv*12; Nn=np.frombuffer(b,'<f4',nv*3,q).reshape(-1,3) if fl&16 else None; i=b.find(struct.pack('<I',2),p+0xc00 if 0 else st+struct.unpack_from('<I',b,p+4)[0]); G.append((V,T[:,[1,0,3]],U,Nn,C,hex(fl)))
            if t in(0x10,0x1A): walk(o+12,o+12+s)
            o+=12+s
    walk(0,len(b)); return G,b
if __name__=='__main__':
    G,b=rd(sys.argv[1])
    for V,F,U,Nn,C,fl in G: print(fl,'verts',len(V),'tris',len(F),'min',V.min(0).round(3),'max',V.max(0).round(3),'col',None if C is None else C.mean(0).round(0))
    import re; print(set(re.findall(rb'[A-Za-z_0-9]{5,31}\0',b)))
