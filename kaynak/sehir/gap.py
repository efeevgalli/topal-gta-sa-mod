import numpy as np, pickle, collections
from place import *
import bill
N=[n.lower() for n in bill.BILL]; seen={}
for n in N:
    if n not in E: continue
    for m,j in E[n][1]: seen.setdefault(m,set()).add(n)
print(len(seen),'models')
def tris(m):
    o=[]
    for k,(V,g) in enumerate(model(m)):
        T=g['tri']; nn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); a=np.linalg.norm(nn,axis=1)/2; ok=a>1e-4
        for t,nv,ar,mt in zip(T[ok],nn[ok],a[ok],g['mat'][ok]): o.append((V[t],nv/np.linalg.norm(nv),ar,g['mats'][mt][1].lower()))
    return o
if __name__=='__main__':
    for m,s in sorted(seen.items()):
        T=tris(m); res=collections.Counter(); 
        for P,n,a,tx in T:
            if tx not in s or a<1: continue
            c=P.mean(0)
            for P2,n2,a2,t2 in T:
                if t2==tx or a2<1 or abs(n@n2)<.98: continue
                d=float((P2.mean(0)-c)@n)
                if abs(d)>1.2: continue
                # overlap: centroid projected inside bbox of the other
                h=np.cross([0,0,1],n); h/=np.linalg.norm(h)+1e-9; q=P2@h; z=P2[:,2]
                if q.min()-.1<=c@h<=q.max()+.1 and z.min()-.1<=c[2]<=z.max()+.1: res[(t2,round(d,3),'same' if n@n2>0 else 'opp')]+=1
        I0=[j for x in s for mm,j in E[x][1] if mm==m]
        print(m,len(set(I0)),sorted(s),dict(res.most_common(4)))
