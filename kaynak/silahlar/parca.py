"""weapon parts with their own frames applied: parts(dff bytes) -> [(name, V in hand space, N, uv, tri)]"""
import struct,numpy as np
from dfflib import geos,walk
def parts(b):
    F=[];nm=[];at=[]
    for ty,o,s in walk(b,0,len(b)):
        if ty==0x0E:
            n=struct.unpack_from('<i',b,o+12)[0]
            for i in range(n): f=struct.unpack_from('<12f2i',b,o+16+56*i); F.append((np.array(f[:9]).reshape(3,3),np.array(f[9:12]),f[12]))
        if ty==0x253F2FE: nm.append(b[o:o+s].split(b'\0')[0].decode())
        if ty==0x14: at.append(struct.unpack_from('<2i',b,o+12))
    g,_=geos(b); g=[x[0] if isinstance(x,list) else x for x in g]; o=[]
    for fi,gi in at:
        x=g[gi]; V=x['V']; NN=x['N'] if x['N'] is not None else np.tile([0,0,1.],(len(V),1)); k=fi
        while k>=0: R,p,pa=F[k]; V=V@R+p; NN=NN@R; k=pa
        o.append((nm[fi] if fi<len(nm) else str(fi),V,NN,x['uv'],x['tri']))
    return o
