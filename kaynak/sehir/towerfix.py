"""far copy of the round glass tower gets a little slimmer, so it stays behind the detailed one while both are drawn"""
import io,contextlib,struct,numpy as np
from frames import geoms,rd,tc,CH
with contextlib.redirect_stdout(io.StringIO()): from zsim import C,hit,step
m='lodlsfargo1_lan'; a=rd(m+'.dff',tc); b=bytearray(a); IN=2.2
for o,s in geoms(b,0,len(b)):
    p=o+24; fmt,nt,nv,nm=struct.unpack_from('<IIII',b,p); p+=16; uvs=(fmt>>16)&255 or (2 if fmt&0x80 else 1 if fmt&4 else 0); assert not fmt&0x1000000
    if fmt&8: p+=4*nv
    p+=8*nv*uvs; tri=np.frombuffer(b,'<u2',nt*4,p).reshape(-1,4)[:,[1,0,3]].astype(int); p+=8*nt+24; V=np.frombuffer(b,'<f4',nv*3,p).reshape(-1,3).copy()
    n=np.cross(V[tri[:,1]]-V[tri[:,0]],V[tri[:,2]]-V[tri[:,0]]); L=np.linalg.norm(n,axis=1)+1e-9; w=(abs(n[:,2])/L<.3)&(L>2); u=n/L[:,None]
    _,g=np.unique(V.round(2),axis=0,return_inverse=True); g=g.ravel(); S=np.zeros((g.max()+1,3))
    for t,nn in zip(tri[w],u[w]):
        for k in {g[i] for i in t}: S[k]+=nn
    S[:,2]=0; l=np.linalg.norm(S,axis=1,keepdims=True); d=np.where(l>.3,S/np.maximum(l,1e-9),0); N=V-IN*d[g]; b[p:p+nv*12]=N.astype('<f4').tobytes(); print('points',nv,'moved',int((np.abs(N-V)>.1).any(1).sum()))
assert len(a)==len(b); open(f'outd/{m}.dff','wb').write(b)
def walls(x):
    out=[]; fr,P=C.dff(bytes(x))
    for f,g in P:
        M=fr[f][1]; V=(np.c_[g['V'],np.ones(len(g['V']))]@M)[:,:3] if fr[f][2]>=0 else g['V']
        for t in g['tri']:
            n=np.cross(V[t[1]]-V[t[0]],V[t[2]]-V[t[0]]); l=np.linalg.norm(n)
            if l>8 and abs(n[2])/l<.3: out.append((V[t],n/l,l))
    return out
H=walls(rd('wellsfargo1_lan.dff',tc)); rng=np.random.default_rng(1); A=np.array([x[2] for x in H]); I=rng.choice(len(H),1500,p=A/A.sum()); r=rng.random((1500,2)); r=np.where(r.sum(1,keepdims=True)>1,1-r,r)
T=np.array([H[i][0] for i in I]); N=np.array([H[i][1] for i in I]); pts=T[:,0]+r[:,:1]*(T[:,1]-T[:,0])+r[:,1:]*(T[:,2]-T[:,0]); HT=[x[0] for x in H]; c=pts.mean(0)
old,new=[[x[0] for x in walls(q)] for q in(a,b)]
for D_ in(150,200,270):
    z0=[];z1=[]
    for an in(0,90,180,270):
        an=np.radians(an); o=c+D_*np.array([np.cos(an),np.sin(an),0]); o[2]=pts[:,2].min()+10; d=pts-o; z=np.linalg.norm(d,axis=1); d=d/z[:,None]; vis=((N*d).sum(1)<-.1)&(hit(o,d,HT)>z-.3)
        for q,l in((old,z0),(new,z1)): l+=list((hit(o,d,q)-z<step(z))[vis])
    print(f'{D_} m: far copy shows through on {100*np.mean(z0):.0f}% -> {100*np.mean(z1):.0f}%')
