import sys,struct; b=open(r"D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/gta_sa.exe",'rb').read(); pe=struct.unpack_from('<I',b,0x3c)[0]; n=struct.unpack_from('<H',b,pe+6)[0]; so=pe+24+struct.unpack_from('<H',b,pe+20)[0]; S=[struct.unpack_from('<8sIIII',b,so+40*i) for i in range(n)]
def off(va):
    for nm,vs,rva,rs,ro in S:
        if rva<=va-0x400000<rva+rs: return ro+va-0x400000-rva
G=struct.unpack_from('<27I',b,off(0x8A6168))
for op in map(lambda x:int(x,16),sys.argv[1:]):
    g=G[op//100]; c=b[off(g):off(g)+200]; base=0; i=0
    # find  add/lea eax,-base ; movzx r8,[eax+T1] ; jmp [r*4+T2]
    import re
    m=re.search(rb'\xFF\x24[\x85\x8D\x95\x9D\xB5\xBD](....)',c,re.S); T2=struct.unpack('<I',m[1])[0]; m1=re.search(rb'\x0F\xB6[\x80-\xBF](....)',c[:m.start()],re.S); T1=struct.unpack('<I',m1[1])[0] if m1 else None
    bs=re.findall(rb'(?:\x05|\x8D[\x40-\xBF]|\x2D|\x81[\xC0-\xEF])(....)',c[:m.start()],re.S); bv=[struct.unpack('<i',x)[0] for x in bs]; base=[abs(x) for x in bv if abs(x)//100==op//100 or abs(x)==op//100*100]; base=base[0] if base else op//100*100
    k=op-base; idx=b[off(T1)+k] if T1 else k; print(hex(op),'group',hex(g),'base',base,'->',hex(struct.unpack_from('<I',b,off(T2)+4*idx)[0]))
