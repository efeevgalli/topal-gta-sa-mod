import struct,re,pickle,numpy as np,sys; G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas'
b=open(G+'/data/script/main.scm','rb').read()
def seg(o): return struct.unpack_from('<i',b,o+3)[0]      # goto target
o=0; S=[]
for k in range(8):
    if struct.unpack_from('<H',b,o)[0]!=2: break
    S.append(o); o=seg(o)
print([hex(x) for x in S]); 
# third segment: missions
p=S[2]+8; mainsz,big,n,nex,loc=struct.unpack_from('<IIHHI',b,p); off=struct.unpack_from(f'<{n}I',b,p+16); print('main',mainsz,'missions',n,'first',off[:4])
g=open(G+'/text/american.gxt','rb').read(); 
def gxt():
    D={}; o=4; nt=struct.unpack_from('<I',g,o+4)[0]//12; T=[struct.unpack_from('<8sI',g,o+8+12*i) for i in range(nt)]
    for j,(nm,q) in enumerate(T):
        if j: q+=8
        ks=struct.unpack_from('<I',g,q+4)[0]//8; base=q+8+8*ks+8
        for i in range(ks): to,h=struct.unpack_from('<II',g,q+8+8*i); e=g.index(b'\0',base+to); D.setdefault(h,(nm.split(b'\0')[0].decode(),g[base+to:e].decode('latin1')))
    return D
import zlib; X=gxt(); jam=lambda s:(~zlib.crc32(s.upper().encode()))&0xffffffff
M=[]; ends=list(off[1:])+[len(b)]
for i,(a,e) in enumerate(zip(off,ends)):
    c=b[a:e]; nm=re.search(rb'\xa4\x03\x09([\x20-\x7e\0]{8})',c); nm=nm[1].split(b'\0')[0].decode() if nm else '?'
    t=[X.get(jam(m[1].split(b'\0')[0].decode('latin1'))) for m in re.finditer(rb'\xba\x00\x09([\x20-\x7e\0]{8})',c)]; t=[x[1] for x in t if x]
    P=[]
    for m in re.finditer(rb'(?=\x06(....)\x06(....)\x06(....))',c,re.S):
        x,y,z=[struct.unpack('<f',v)[0] for v in m.groups()]
        if 30<abs(x)<3000 and 30<abs(y)<3000 and -30<z<600 and abs(x)+abs(y)>120: P.append((x,y,z))
    M.append((i,nm,t[:2],np.array(P).reshape(-1,3)))
pickle.dump(M,open('scm.pkl','wb'))
for i,nm,t,P in M: print(i,nm,(t[0][:26] if t else '-'),len(P),end=' | ')
