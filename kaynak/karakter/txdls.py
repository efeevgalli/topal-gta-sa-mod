import struct,sys
def chunks(b,o,e):
    while o+12<=e:
        t,s,v=struct.unpack_from('<III',b,o); yield t,o+12,s,v; o+=12+s
for p in sys.argv[1:]:
    b=open(p,'rb').read(); print(p)
    for t,o,s,v in chunks(b,0,len(b)):
        if t!=0x16: continue
        for t2,o2,s2,v2 in chunks(b,o,o+s):
            if t2!=0x15: continue
            d=o2+12
            plat,flt=struct.unpack_from('<II',b,d)
            name=b[d+8:d+40].split(b'\0')[0].decode('latin1')
            fmt,d3d,w,h,dep,mips,rt,comp=struct.unpack_from('<IIHHBBBB',b,d+72)
            print('  ',name,f'{w}x{h}',dep,'mips',mips,'fmt',hex(fmt),'d3d',struct.pack('<I',d3d) if d3d>1000 else d3d,'plat',plat,'ver',hex(v2))
