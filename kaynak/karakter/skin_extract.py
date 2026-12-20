import struct,sys,os
img,out=sys.argv[1:3]; b=open(img,'rb'); n=struct.unpack('<4sI',b.read(8))[1]
D={}
for _ in range(n):
    o,s,_s,nm=struct.unpack('<IHH24s',b.read(32)); D[nm.split(b'\0')[0].decode('latin1').lower()]=(o*2048,s*2048)
for f in sys.argv[3:]:
    o,s=D[f]; b.seek(o); open(os.path.join(out,f),'wb').write(b.read(s))
print('extracted',len(sys.argv)-3)
