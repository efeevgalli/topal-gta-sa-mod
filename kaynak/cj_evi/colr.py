"""collision files: read (COLL/COL2/COL3) and write (COL2)"""
import struct,numpy as np
def read(b):
    o=0; R=[]
    while o+32<=len(b) and b[o:o+3]==b'COL':
        v=b[o:o+4]; s,=struct.unpack_from('<I',b,o+4); nm=b[o+8:o+30].split(b'\0')[0].decode('latin1'); mid,=struct.unpack_from('<H',b,o+30); q=o+32; M=dict(v=v,name=nm,id=mid,size=s)
        if v==b'COLL':
            f=struct.unpack_from('<10f',b,q); M.update(r=f[0],c=f[1:4],lo=f[4:7],hi=f[7:10]); q+=40; n,=struct.unpack_from('<I',b,q); q+=4
            M['sph']=[struct.unpack_from('<4f4B',b,q+20*i) for i in range(n)]; q+=20*n+4; n,=struct.unpack_from('<I',b,q); q+=4
            M['box']=[struct.unpack_from('<6f4B',b,q+28*i) for i in range(n)]; q+=28*n; n,=struct.unpack_from('<I',b,q); q+=4
            M['V']=np.frombuffer(b,'<f4',3*n,q).reshape(-1,3); q+=12*n; n,=struct.unpack_from('<I',b,q); q+=4; M['F']=[struct.unpack_from('<III4B',b,q+16*i) for i in range(n)]
        else:
            f=struct.unpack_from('<10f',b,q); M.update(lo=f[0:3],hi=f[3:6],c=f[6:9],r=f[9]); q+=40
            ns,nb,nf,nl,_,fl,os_,ob,ol,ov,of,op=struct.unpack_from('<HHHBBIIIIIII',b,q); base=o+4; M.update(fl=fl,hdr=(ns,nb,nf,nl,fl,os_,ob,ol,ov,of,op))
            if v in(b'COL3',b'COL4'): M['sh']=struct.unpack_from('<III',b,q+36)
            M['sph']=[struct.unpack_from('<4f4B',b,base+os_+20*i) for i in range(ns)]; M['box']=[struct.unpack_from('<6f4B',b,base+ob+28*i) for i in range(nb)]
            M['F']=[struct.unpack_from('<HHHBB',b,base+of+8*i) for i in range(nf)]; nv=max([max(x[:3]) for x in M['F']],default=-1)+1; M['V']=np.frombuffer(b,'<i2',nv*3,base+ov).reshape(-1,3)/128. if nv else np.zeros((0,3)); M['raw']=b[o:o+8+s]
        R.append(M); o+=s+8
    return R
