"""walks a person (0.35 m radius, 0.35 m step) over the collision of the new files; also checks the places the missions use"""
import numpy as np,colr,sys; from sahne import YER,rot
D='paket/Topal CJ Evi/stream/'; A={}
for f in('topalcj.col','int_la_2.col','lae2_4.col'):
    for c in colr.read(open(D+f,'rb').read()): A[c['name'].lower()]=c
def tri(c,P,R=np.eye(3)):
    T=[]
    V=c['V']@R.T+P
    for f in c['F']: T.append(V[list(f[:3])])
    for b in c['box']:
        l,h=np.array(b[:3]),np.array(b[3:6]); q=np.array([(x,y,z) for z in(l[2],h[2]) for x,y in((l[0],l[1]),(h[0],l[1]),(h[0],h[1]),(l[0],h[1]))])@R.T+P
        for a in((0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): T+=[q[[a[0],a[1],a[2]]],q[[a[0],a[2],a[3]]]]
    return np.array(T)
def of(mid,n): a=[a for a in YER if a[2]==mid][0]; return tri(A[n],np.array(a[4]),rot(a[5]))
G=np.array([[(2470,-1720,12.45),(2520,-1720,12.45),(2520,-1670,12.45)],[(2470,-1720,12.45),(2520,-1670,12.45),(2470,-1670,12.45)]])
OUT=np.concatenate([tri(A['tcj_ev'],np.array([2494.5,-1700.,14.])),G]); IN=np.concatenate([of(14476,'carlscrap'),of(14471,'carls_moms_kit2'),of(14472,'carls_moms_kit1'),of(14477,'carlsbits')])
def ray(T,o,d,m):
    e1,e2=T[:,1]-T[:,0],T[:,2]-T[:,0]; h=np.cross(d,e2); a=(e1*h).sum(1); ok=abs(a)>1e-9; f=1/np.where(ok,a,1); s=o-T[:,0]; u=f*(s*h).sum(1); q=np.cross(s,e1); v=f*(q@d); t=f*(e2*q).sum(1); t=t[ok&(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(t>1e-6)&(t<=m)]; return t.min() if len(t) else None
def ground(T,p,up=.9): t=ray(T,np.array([p[0],p[1],p[2]+up]),np.array([0,0,-1.]),up+1.2); return None if t is None else p[2]+up-t
def walk(T,name,z,pts,want=None):
    p=np.array([*pts[0],z]); z0=ground(T,p); assert z0 is not None,name; p[2]=z0
    for q in pts[1:]:
        q=np.array(q); 
        while np.linalg.norm(q-p[:2])>.02:
            d=(q-p[:2]); L=np.linalg.norm(d); s=min(.1,L); d3=np.array([*(d/L),0])
            for h in(.55,1.0,1.6):
                for off in(-.25,0,.25):
                    o=p+[-d3[1]*off,d3[0]*off,h]; t=ray(T,o,d3,.3 if L>.35 else .02)
                    if t is not None: return f'{name}: BLOCKED at {p.round(2)} h {h}'
            n=np.array([*(p[:2]+d3[:2]*s),p[2]]); g=ground(T,n,.6)
            if g is None or abs(g-p[2])>.36: return f'{name}: STEP at {n.round(2)} {p[2]:.2f}->{g}'
            n[2]=g; p=n
    return f'{name}: ok, ends at {p.round(2)}'
R=[('steps to the door',OUT,12.5,[(2495.35,-1684),(2495.35,-1690.9)],1),('porch',OUT,12.5,[(2495.35,-1684),(2495.35,-1690.6)],1),('outside stairs to the roof',OUT,13.8,[(2487.45,-1691.2),(2487.45,-1699.3),(2488.7,-1699.3),(2488.7,-1691.85),(2490.0,-1691.85),(2492.4,-1693.0),(2492.4,-1694.6),(2494.6,-1695.2),(2494.6,-1706),(2495.4,-1710.8)],1),('to the sofa',OUT,20.55,[(2494.5,-1696),(2494.5,-1701),(2498.6,-1701.0),(2500.3,-1701.1),(2500.3,-1703.5)],1),('garage',OUT,12.5,[(2505.5,-1686),(2505.5,-1698)],1),('porch wall',OUT,13.8,[(2491,-1692),(2491,-1696)],0),('roof rail',OUT,20.55,[(2500,-1697),(2504,-1697)],0),
 ('front door - kitchen',IN,1013.8,[(2496,-1692.3),(2496.4,-1697),(2496,-1703.8),(2495.8,-1707.5),(2498,-1709)],1),('hatch side',IN,1013.8,[(2496,-1704),(2495.0,-1704.3),(2495.0,-1706.2)],1),('hatch is closed',IN,1013.8,[(2493.2,-1706.0),(2493.2,-1704.2)],0),('stairs up',IN,1013.8,[(2496.4,-1700.8),(2499.4,-1700.8),(2499.4,-1707.6),(2492.6,-1707.6),(2492.6,-1705)],1)]
bad=0
for n,T,z,p,w in R: r=walk(T,n,z,p); ok=(': ok' in r)==bool(w); bad+=not ok; print('PASS' if ok else 'FAIL',r)
# places the missions and pickups use must be free, with ground below
for x,y,z,T in((2495.33,-1690.75,13.9,OUT),(2497.3,-1684.7,12.6,OUT),(2489.6,-1683.3,12.6,OUT),(2482,-1696,12.6,OUT),(2493.5,-1700.8,1014.27,IN),(2495.8,-1700.6,1017.8,IN),(2492.5,-1700.8,1017.8,IN)):
    g=ground(T,(x,y,z)); hit=[ray(T,np.array([x,y,z+.6]),np.array([np.cos(a),np.sin(a),0]),.3) for a in np.linspace(0,6.28,9)[:8]]; ok=g is not None and abs(g-z)<.9 and not any(h is not None for h in hit); bad+=not ok; print('PASS' if ok else 'FAIL','place',x,y,z,'ground',g)
c=ray(OUT,np.array([2498.947,-1690.0,14.401]),np.array([2.25,11.8,3.1])/np.linalg.norm([2.25,11.8,3.1]),11); bad+=c is not None; print('PASS' if c is None else 'FAIL','camera of the first mission sees the street',c); print('problems',bad)
