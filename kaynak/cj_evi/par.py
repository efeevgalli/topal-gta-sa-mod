from sahne import *
for mid in(14477,14490,14491,14478,14489,14471,14472):
    a=[a for a in YER if a[2]==mid][0]; print('==',mid,IDE[mid],a[4],a[5]); L=model(mid)
    for t,tx,c,P,U,K in L:
        P=P@rot(a[5]).T+a[4]; q=np.round(P.reshape(-1,3),2); _,inv=np.unique(q,axis=0,return_inverse=True); T=inv.reshape(-1,3); p=list(range(T.max()+1))
        def f(x):
            while p[x]!=x: p[x]=p[p[x]]; x=p[x]
            return x
        for u,v,w in T: p[f(u)]=f(v); p[f(v)]=f(w)
        r=np.array([f(x) for x in T[:,0]]); g=[]
        for k in np.unique(r): Q=P[r==k].reshape(-1,3); g.append((len(Q)//3,Q.min(0).round(2).tolist(),Q.max(0).round(2).tolist()))
        g.sort(reverse=True); print(' ',tx,c,'tris',len(P),'uv',U.reshape(-1,2).min(0).round(2),U.reshape(-1,2).max(0).round(2)); [print('     ',x) for x in g[:7]]
