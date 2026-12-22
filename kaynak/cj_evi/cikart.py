"""takes given faces out of one collision model of a file: the last faces move into their place"""
import struct,numpy as np,colr
def cikar(b,model,bad):
    b=bytearray(b); o=0
    while b[o:o+3]==b'COL':
        s,=struct.unpack_from('<I',b,o+4); nm=bytes(b[o+8:o+30]).split(b'\0')[0].decode('latin1').lower()
        if nm==model:
            q=o+32+40; ns,nb,nf,nl,_,fl,os_,ob,ol,ov,of,op=struct.unpack_from('<HHHBBIIIIIII',b,q); p=o+4+of; c=colr.read(bytes(b[o:o+8+s]))[0]; K=[i for i in range(nf) if bad(c['V'][list(c['F'][i][:3])])]; keep=[bytes(b[p+8*i:p+8*i+8]) for i in range(nf) if i not in K]
            b[p:p+8*len(keep)]=b''.join(keep); struct.pack_into('<H',b,q+4,len(keep)); print(nm,'faces',nf,'->',len(keep),'taken out',len(K),'flags',fl); return bytes(b)
        o+=s+8
zero=lambda T:np.linalg.norm(np.cross(T[1]-T[0],T[2]-T[0]))<1e-9
