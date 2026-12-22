"""the game's own road and footpath points, read from gta3.img (only read): nearest point, distance along the road"""
import struct,pickle,os,math,heapq
G=r'D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/models/gta3.img'
def build():
    f=open(G,'rb'); h=f.read(8); n=struct.unpack('<I',h[4:])[0]; d=f.read(32*n); A={}
    for i in range(n):
        o,s,_,nm=struct.unpack_from('<IHH24s',d,32*i); nm=nm.split(b'\0')[0].decode('latin1').upper()
        if nm.startswith('NODES') and nm.endswith('.DAT'): f.seek(o*2048); A[int(nm[5:-4])]=f.read(s*2048)
    V={};P={};L={}
    for a,b in A.items():
        nn,nv,np_,nav,nl=struct.unpack_from('<5I',b); lk=20+28*nn+14*nav; 
        for i in range(nn):
            _,_,x,y,z,he,li,ar,ni,w,ff,fl=struct.unpack_from('<IIhhhhHHHBBI',b,20+28*i); c=fl&15
            (V if i<nv else P)[(ar,ni)]=(x/8,y/8,z/8,fl); L[(ar,ni)]=[struct.unpack_from('<HH',b,lk+4*(li+k)) for k in range(c)]
    pickle.dump((V,P,L),open('yol.pkl','wb')); return V,P,L
V,P,L=pickle.load(open('yol.pkl','rb')) if os.path.exists('yol.pkl') else build()
boat=lambda fl:fl>>7&1
def near(S,x,y,z=None,k=1):
    r=sorted(((math.hypot(v[0]-x,v[1]-y)+(abs(v[2]-z)*1.5 if z is not None else 0),q) for q,v in S.items() if not boat(v[3])))[:k]; return [(round(d,1),q,S[q][:3]) for d,q in r]
def route(a,b):
    Q=[(0,a)]; D={a:0}; B={}
    while Q:
        d,q=heapq.heappop(Q)
        if q==b: break
        if d>D[q]: continue
        for t in L[q]:
            if t not in V: continue
            e=d+math.dist(V[q][:3],V[t][:3])
            if e<D.get(t,1e18): D[t]=e; B[t]=q; heapq.heappush(Q,(e,t))
    if b not in D: return None
    p=[b]
    while p[-1]!=a: p.append(B[p[-1]])
    return D[b],p[::-1]
if __name__=='__main__':
    print(len(V),len(P)); 
    for nm,x,y in (('benzin',1941,-1773),('cluckin',2404,-1891),('grove',2485,-1668)): print(nm,near(V,x,y)[0],near(P,x,y)[0])
