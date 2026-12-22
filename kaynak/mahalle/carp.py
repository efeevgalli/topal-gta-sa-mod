"""the game's collision world around a point: triangles (boxes turned into triangles), with the name of the model"""
import numpy as np,pickle,os,glob
from rw import *; import colr
from sahne import YER,IDE,rot
if os.path.exists('col.pkl'): COL=pickle.load(open('col.pkl','rb'))
else:
    COL={}
    for a in('gta3.img','gta_int.img'):
        f,D=img(a)
        for k in D:
            if k.endswith('.col'):
                for m in colr.read(rd(k)): COL[m['name'].lower()]=dict(V=np.array(m['V'],'f4'),F=np.array([x[:3] for x in m['F']],int).reshape(-1,3),box=[x[:6] for x in m['box']],sph=[x[:4] for x in m['sph']])
    for f in glob.glob(G+'modloader/**/*.col',recursive=True):
        for m in colr.read(open(f,'rb').read()): COL[m['name'].lower()]=dict(V=np.array(m['V'],'f4'),F=np.array([x[:3] for x in m['F']],int).reshape(-1,3),box=[x[:6] for x in m['box']],sph=[x[:4] for x in m['sph']])
    pickle.dump(COL,open('col.pkl','wb'))
BF=np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]])
_t={}
def tris(n):
    if n in _t: return _t[n]
    m=COL.get(n); L=[]
    if m is not None:
        if len(m['F']): L.append(m['V'][m['F']])
        for b in m['box']:
            v=np.array([[b[3*(i>>2&1)],b[1+3*(i>>1&1)],b[2+3*(i&1)]] for i in range(8)]); L.append(v[BF])
        for x,y,z,r in m['sph']:
            r*=.8; v=np.array([[x+r*(1 if i>>2&1 else -1),y+r*(1 if i>>1&1 else -1),z+r*(1 if i&1 else -1)] for i in range(8)]); L.append(v[BF])
    _t[n]=np.concatenate(L).astype('f4') if L else None; return _t[n]
INST=[(a[4],a[5],IDE[a[2]][0].lower(),a[3]&255) for a in YER if a[2] in IDE and not IDE[a[2]][0].lower().startswith('lod')]
IP=np.array([a[0] for a in INST]); IA=np.array([a[3] for a in INST])
def around(x,y,z,R=30,reach=160):
    T=[]; N=[]
    for i in np.where((np.hypot(IP[:,0]-x,IP[:,1]-y)<reach)&((IA==0)|(IA==13)))[0]:
        p,q,n,_=INST[i]; t=tris(n)
        if t is None: continue
        w=t@rot(q).T+np.array(p); lo=w.min(1); hi=w.max(1); k=(lo[:,0]<x+R)&(hi[:,0]>x-R)&(lo[:,1]<y+R)&(hi[:,1]>y-R)&(lo[:,2]<z+25)&(hi[:,2]>z-12)
        if k.any(): T.append(w[k]); N+=[n]*int(k.sum())
    return (np.concatenate(T).astype('f8') if T else np.zeros((0,3,3))),np.array(N)
class W:
    def __init__(s,x,y,z,R=30):
        s.P,s.N=around(x,y,z,R); s.a=s.P[:,0]; s.e1=s.P[:,1]-s.a; s.e2=s.P[:,2]-s.a; s.nn=np.cross(s.e1,s.e2)
    def ray(s,o,d,far=1e9):
        """nearest hit distance and index, inf when free"""
        if not len(s.P): return np.inf,-1
        d=np.asarray(d,float); o=np.asarray(o,float); h=np.cross(d,s.e2); det=(s.e1*h).sum(1); ok=abs(det)>1e-9; inv=np.where(ok,1/np.where(ok,det,1),0); q0=o-s.a; u=(q0*h).sum(1)*inv; q=np.cross(q0,s.e1); v=(q@d)*inv; t=(s.e2*q).sum(1)*inv; g=ok&(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(t>1e-3)
        if not g.any(): return np.inf,-1
        i=np.where(g)[0][np.argmin(t[g])]; return t[i],i
    def ground(s,x,y,z,up=1.2,down=3.):
        t,i=s.ray((x,y,z+up),(0,0,-1)); return None if t>up+down else (z+up-t,i)
if __name__=='__main__': print(len(COL),'collision models',len(INST),'placed'); w=W(2495,-1680,13.5); print(len(w.P)); print(w.ground(2495,-1680,13.5),w.N[w.ground(2495,-1680,13.5)[1]])
