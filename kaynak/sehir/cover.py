import io,contextlib,numpy as np,collections
with contextlib.redirect_stdout(io.StringIO()): from gap2 import *
# front faces: model -> list of (local centre, local outward normal toward the ad)
F={'billbd1':'bboardback','billbd2':'bboardback','billbd3':'bboardback','bigbillbrd':'bboardback'}
NM=[name(r) for r in I]; LODN={'billbd1':'lodlbd1','billbd2':'lodlbd2','billbd3':'lodlbd3'}
cnt=collections.Counter(NM); print({k:cnt[k] for k in list(F)+list(LODN.values())+['lodbigbillbrd']})
def cand(c,n,skip):
    out=[]
    for j in np.where(np.hypot(*(XY-c)[:,:2].T)<200)[0]:
        m=NM[j]
        if m in F or m.startswith('lodlbd') or j==skip: continue
        q=TT(m)
        if q is None: continue
        R=rot(I[j][5:9]).T; P=q[0]@R+XY[j]; N_=q[1]@R; d=(P.mean(1)-c)@n; h=np.cross([0,0,1],n); u=(P-c)@h; z=P[...,2]-c[2]
        ok=(N_@n>.95)&(d>-.3)&(d<2)&(u.min(1)<2)&(u.max(1)>-2)&(z.min(1)<1.2)&(z.max(1)>-1.2)&(np.ptp(u,axis=1)>6)
        for i in np.where(ok)[0]: out.append((m,q[2][i],round(float(d[i]),2)))
    return out
miss=[]; tot=0
for j,m in enumerate(NM):
    if m not in F: continue
    R=rot(I[j][5:9]).T; sides={}
    for P,n,a,t in tris(m):
        if t==F[m] and a>20: sides.setdefault(tuple((-n).round(2)),[]).append(P)
    for n,L in sides.items():
        P=np.concatenate(L)@R+XY[j]; c=(P.min(0)+P.max(0))/2; nn=np.array(n)@R; nn/=np.linalg.norm(nn); o=cand(c,nn,j); tot+=1
        hd=[x for x in o if not x[0].startswith('lod')]; ld=[x for x in o if x[0].startswith('lod')]
        if not hd or not ld: miss.append((m,j,c.round(0).tolist(),'HD '+str(hd[:1]),'LOD '+str(ld[:1])))
print('sides',tot,'without HD or LOD ad',len(miss)); [print(x) for x in miss]
