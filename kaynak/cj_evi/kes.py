"""cut a box out of a set of triangles (V: n,3,k ; first three numbers are the place)"""
import numpy as np
def side(poly,ax,v,s):
    """split a polygon at coordinate v: (part with s*(x-v)>=0, other part)"""
    A,B=[],[]; n=len(poly)
    for i in range(n):
        p,q=poly[i],poly[(i+1)%n]; a,b=s*(p[ax]-v),s*(q[ax]-v)
        if a>=0: A.append(p)
        if a<=0: B.append(p)
        if a*b<0: t=a/(a-b); m=p+(q-p)*t; A.append(m); B.append(m)
    return A,B
def cut(V,box,tag=None):
    lo,hi=box; out=[]; tg=[]
    for i,T in enumerate(V):
        if (T[:,:3].max(0)<=np.array(lo)+1e-6).any() or (T[:,:3].min(0)>=np.array(hi)-1e-6).any(): out.append(T); tg.append(i); continue
        poly=list(T)
        for ax in range(3):
            for v,s in((lo[ax],1),(hi[ax],-1)):
                if len(poly)<3: break
                poly,o=side(poly,ax,v,s)
                for k in range(1,len(o)-1):
                    t=np.array([o[0],o[k],o[k+1]])
                    if np.linalg.norm(np.cross(t[1,:3]-t[0,:3],t[2,:3]-t[0,:3]))>1e-6: out.append(t); tg.append(i)
    return np.array(out),np.array(tg)
# openings of the new rooms: passage + serving hatch between living room and kitchen, bigger windows
GEC=((2494.60,-1705.32,1013.752),(2496.97,-1704.85,1016.60)); SRV=((2492.05,-1705.32,1014.80),(2494.60,-1704.85,1016.60))
KUZEY=((2491.00,-1693.80,1013.95),(2494.10,-1693.40,1016.85)); YATAK=((2490.30,-1704.30,1017.65),(2490.47,-1700.20,1020.42)); MUT=((2493.75,-1712.95,1014.40),(2497.45,-1712.60,1016.75))

SAN=((2493.17,-1704.02,4),(2492.33,-1704.07,-3),(2493.2,-1702.02,184))      # dining chairs: x, y, turned by
