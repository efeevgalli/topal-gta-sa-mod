import struct,zlib,importlib.util
b=open('text/american.gxt','rb').read()
off,=struct.unpack_from('<I',b,20); cnt=struct.unpack_from('<I',b,off+4)[0]//8; dat=off+8+cnt*8+8
T={}
for j in range(cnt):
    p,h=struct.unpack_from('<II',b,off+8+j*8); T[h]=b[dat+p:b.index(b'\0',dat+p)]
for k in 'DEAD BUSTED M_PASSD M_PASS M_FAIL FEP_STG FEP_STA FEP_OPT FEP_QUI FEP_BRI FEP_MAP FEP_RES FES_NGA FES_LOA LOADCOL FEQ_SRE FEQ_SRW FESZ_QR FEH_STA FEH_MAP'.split():
    print(k,T.get(zlib.crc32(k.encode())^0xffffffff))
print([v for v in T.values() if b'\xa3' in v][:6])
e=open('gta-sa.exe','rb').read()
pe,=struct.unpack_from('<I',e,0x3c); ns,=struct.unpack_from('<H',e,pe+6); os_,=struct.unpack_from('<H',e,pe+20); base,=struct.unpack_from('<I',e,pe+52)
secs=[struct.unpack_from('<8sIIII',e,pe+24+os_+i*40) for i in range(ns)]
for a in range(0xBAB22C,0xBAB22C+64,4):
    i=-1;hits=[]
    while (i:=e.find(struct.pack('<I',a),i+1))>=0:
        for n,vs,va,rs,rp in secs:
            if rp<=i<rp+rs: hits.append((hex(base+va+i-rp),e[i-8:i+12].hex()))
    print(hex(a),len(hits),hits[:3])
