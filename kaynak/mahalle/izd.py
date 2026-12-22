"""rays into what is really drawn (grove.npz)"""
import numpy as np
z=np.load('grove.npz'); F=z['files']; P=[];NM=[]
for i,f in enumerate(F): P.append(z[f'P{i}']); NM+=[i]*len(z[f'P{i}'])
P=np.concatenate(P).astype('f8'); NM=np.array(NM); A=P[:,0]; E1=P[:,1]-A; E2=P[:,2]-A
def ray(o,d,skip=()):
    d=np.asarray(d,float); o=np.asarray(o,float); h=np.cross(d,E2); det=(E1*h).sum(1); ok=abs(det)>1e-9; inv=np.where(ok,1/np.where(ok,det,1),0); q0=o-A; u=(q0*h).sum(1)*inv; q=np.cross(q0,E1); v=(q@d)*inv; t=(E2*q).sum(1)*inv; g=ok&(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(t>1e-3)
    for s in skip: g&=~np.isin(NM,[i for i,f in enumerate(F) if s in str(f)])
    if not g.any(): return np.inf,''
    i=np.where(g)[0][np.argmin(t[g])]; return t[i],str(F[NM[i]]).split('__')[-1]
