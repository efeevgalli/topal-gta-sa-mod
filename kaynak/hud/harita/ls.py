import struct,sys
def names(p):
    b=open(p,'rb').read(); o=12
    r=[]; 
    def ch(o): return struct.unpack_from('<III',b,o)
    t,s,v=ch(0); end=12+s; o=12
    while o<end:
        t,s,v=ch(o)
        if t==0x15:
            q=o+24; pid,flt=struct.unpack_from('<II',b,q); nm=b[q+8:q+40].split(b'\0')[0].decode(); al=b[q+40:q+72].split(b'\0')[0].decode(); rf,d3=struct.unpack_from('<II',b,q+72); w,h,d,mip=struct.unpack_from('<HHBB',b,q+80)
            r.append((nm,al,w,h,mip,hex(rf),b[q+76:q+80],hex(flt)))
        o+=12+s
    return r
for p in sys.argv[1:]:
    print(p)
    for x in names(p): print('  ',x)
