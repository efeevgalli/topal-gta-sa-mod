import struct,sys
d=open('oku.bin','rb').read(); pe=struct.unpack_from('<I',d,0x3C)[0]; n=struct.unpack_from('<H',d,pe+6)[0]; o=pe+24+struct.unpack_from('<H',d,pe+20)[0]; S=[struct.unpack_from('<8sIIII',d,o+40*i) for i in range(n)]
def calls(to):
    r=[]
    for nm,vs,va,rs,ro in S:
        b=d[ro:ro+rs]; i=-1
        for op in(0xE8,0xE9):
            i=b.find(bytes([op]))
            while i>=0 and i+5<=len(b):
                a=0x400000+va+i
                if (a+5+struct.unpack_from('<i',b,i+1)[0])&0xFFFFFFFF==to: r.append(('' if op==0xE8 else 'j')+'%06X'%a)
                i=b.find(bytes([op]),i+1)
    return r
print([(s[0].rstrip(b'\0').decode(),hex(0x400000+s[2]),hex(s[1])) for s in S])
for a in sys.argv[1:]: print(a,calls(int(a,16)))
