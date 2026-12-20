import io,contextlib,numpy as np,collections
with contextlib.redirect_stdout(io.StringIO()): from gap2 import *
NM=[name(r) for r in I]; F=('billbd1','billbd2','billbd3','bigbillbrd'); near=XY[[i for i,m in enumerate(NM) if m in F]]
Q={}; W=[];Nn=[];Tx=[];Md=[]
def big(m):
    if m not in Q:
        try: L=[t for t in tris(m) if t[2]>.5 and abs(t[1][2])<.3]
        except Exception: L=[]
        Q[m]=(np.array([t[0] for t in L]),np.array([t[1] for t in L]),[t[3] for t in L]) if L else None
    return Q[m]
for j,m in enumerate(NM):
    if m in F or m.startswith('lod') or np.hypot(*(near-XY[j])[:,:2].T).min()>450: continue
    q=big(m)
    if q is None: continue
    R=rot(I[j][5:9]).T; W.append(q[0]@R+XY[j]); Nn.append(q[1]@R); Tx+=q[2]; Md+=[m]*len(q[2])
W=np.concatenate(W); Nn=np.concatenate(Nn); C0=W.mean(1); print('faces',len(W))
miss=collections.Counter(); ok_=collections.Counter(); ex=[]; gaps=collections.defaultdict(list)
for j,m in enumerate(NM):
    if m not in F: continue
    R=rot(I[j][5:9]).T; S={}
    for P,n,a,t in tris(m):
        if t=='bboardback' and a>20: S.setdefault(tuple((-n).round(2)),[]).append(P)
    for n,L in S.items():
        P=np.concatenate(L)@R+XY[j]; c=(P.min(0)+P.max(0))/2; nn=np.array(n)@R; nn/=np.linalg.norm(nn); i=np.where(np.hypot(*(C0-c)[:,:2].T)<25)[0]
        d=(C0[i]-c)@nn; u=(W[i]-c)@np.cross([0,0,1],nn); z=W[i][...,2]-c[2]; g=(Nn[i]@nn>.93)&(d>-.3)&(d<2.5)&(u.min(1)<1.5)&(u.max(1)>-1.5)&(z.min(1)<1)&(z.max(1)>-1)
        if g.any(): ok_[m]+=1; gaps[m].append(round(float(d[g].min()),2))
        else: miss[m]+=1; ex.append((m,c.round(0).tolist()))
print('covered',dict(ok_),'missing',dict(miss)); [print(x) for x in ex]
