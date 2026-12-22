from tara import *
import numpy as np, collections, struct, pickle
p=u(0xC6A16C); O=[]
while p and len(O)<200:
    e,nf,ty,cap,cnt,vp,nx=struct.unpack('<IhBxiiII',rd(p,24)); mi=struct.unpack('<h',rd(e+0x22,2))[0]; V=np.frombuffer(rd(vp,cnt*12),np.float32).reshape(-1,3) if cnt>0 else np.zeros((0,3),np.float32); m=u(e+0x14); pos=struct.unpack('<3f',rd(m+0x30,12)) if m else struct.unpack('<3f',rd(e+4,12)); O.append((mi,nf,ty,cap,cnt,pos,V)); p=nx
pickle.dump(O,open('hacim.pkl','wb')); print(len(O),'objects,',sum(o[4] for o in O)//3,'triangles'); 
for mi,nf,ty,cap,cnt,pos,V in O[:60]:
    if not cnt: print(mi,'faces',nf,'empty'); continue
    E=collections.Counter(); T=V.reshape(-1,3,3)
    for t in T:
        k=[tuple(q) for q in t.tolist()]
        for a,b in ((0,1),(1,2),(2,0)): E[(k[a],k[b])]+=1
    bad=sum(max(0,n-E[(b,a)]) for (a,b),n in E.items()); far=np.linalg.norm(V-V[0],axis=1).max(); print(mi,'faces',nf,'type',ty,'tris',cnt//3,'at',[round(x,1) for x in pos],'longest %.0f m'%far,'open edges',bad,'of',sum(E.values()), 'zmin %.1f zmax %.1f'%(V[:,2].min(),V[:,2].max()))
