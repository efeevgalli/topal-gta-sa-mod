import struct,sys,zlib
b=open(sys.argv[1],'rb').read(); print(b[:8],len(b))
n=struct.unpack_from('<I',b,8)[0]//12; print('tables',n)
want={zlib.crc32(k.encode())^0xffffffff:k for k in sys.argv[2:]}
for i in range(n):
    nm=b[12+i*12:20+i*12].split(b'\0')[0].decode(); off,=struct.unpack_from('<I',b,20+i*12)
    o=off if i==0 else off+8
    cnt=struct.unpack_from('<I',b,o+4)[0]//8
    dat=o+8+cnt*8+8
    for j in range(cnt):
        p,h=struct.unpack_from('<II',b,o+8+j*8)
        if h in want:
            s=b[dat+p:b.index(b'\0',dat+p)]; print(nm,want[h],s.decode('cp1254','replace'))
