import struct,sys
G=sys.argv[1]; e=open(G+'/gta_sa.exe','rb').read(); pe=struct.unpack_from('<I',e,0x3c)[0]; ns=struct.unpack_from('<H',e,pe+6)[0]; so=pe+24+struct.unpack_from('<H',e,pe+20)[0]
print('dllchar',hex(struct.unpack_from('<H',e,pe+24+70)[0]))
secs=[]
for i in range(ns):
    nm=e[so+40*i:so+40*i+8]; vs,v,rs,ro=struct.unpack_from('<IIII',e,so+40*i+8); fl,=struct.unpack_from('<I',e,so+40*i+36); secs.append((v,vs,rs,ro)); print(nm,hex(0x400000+v),'vsize',hex(vs),'raw',hex(rs),hex(ro),hex(fl))
def off(va):
    r=va-0x400000
    for v,vs,rs,ro in secs:
        if v<=r<v+max(vs,rs): return ro+r-v
def B(va,n): o=off(va); return e[o:o+n]
if __name__=='__main__':
    print('CreateSkinnedClump'); print(B(0x5A69D0,0x180).hex())
    print('ReleaseGeometry'); print(B(0x5A47B0,0x30).hex())
    print('CGASA'); print(B(0x5A6530,0x4A0).hex())
    print('CGA'); print(B(0x5A55A0,0x120).hex())
    print('keygen'); print(B(0x53CED0,0x100).hex())
    # longest padding runs in .text
    v,vs,rs,ro=secs[0]; t=e[ro:ro+rs]; import re
    r=sorted(((m.end()-m.start(),hex(0x400000+v+m.start())) for m in re.finditer(rb'\x00{60,}|\x90{60,}|\xcc{60,}',t)),reverse=True)[:10]; print(r)
