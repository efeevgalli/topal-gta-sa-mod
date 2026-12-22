import struct
p=open('CALISMA/gor/rw/p.exe','rb').read()
pe=struct.unpack_from('<I',p,0x3c)[0]; ns=struct.unpack_from('<H',p,pe+6)[0]; oh=struct.unpack_from('<H',p,pe+20)[0]; base=struct.unpack_from('<I',p,pe+52)[0]; sec=[struct.unpack_from('<8sIIII',p,pe+24+oh+40*i) for i in range(ns)]
def at(va,n):
    for nm,vs,rva,rs,ro in sec:
        if rva<=va-base<rva+max(vs,rs): o=ro+va-base-rva; return p[o:o+n]
D=lambda a,n:[hex(x) for x in struct.unpack('<%dI'%n,at(a,4*n))]
F=lambda a,n=1:struct.unpack('<%df'%n,at(a,4*n))
