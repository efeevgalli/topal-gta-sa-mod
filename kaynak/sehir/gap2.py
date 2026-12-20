import numpy as np, pickle, collections
from gap import *
XY=np.array([r[2:5] for r in I]); ide=pickle.load(open('ide.pkl','rb'))
print('inst',I[0]); _t={}
def TT(m):
    if m not in _t:
        try: L=tris(m)
        except Exception: L=[]
        L=[t for t in L if t[2]>2]
        _t[m]=(np.array([t[0] for t in L]),np.array([t[1] for t in L]),[t[3] for t in L]) if L else None
    return _t[m]
ID={int(v[0]):k for k,v in ide.items()}
def name(r): return ID.get(int(r[0]),'?')
res=collections.defaultdict(list)
def run():
    for n in N:
        if n not in E: continue
        for p in panels(n,amin=3):
            c,nn=p['c'],p['n']
            for j in np.where(np.hypot(*(XY-c)[:,:2].T)<170)[0]:
                r=I[j]; m=name(r)
                if j==p['j']: continue
                q=TT(m)
                if q is None: continue
                P=q[0]@rot(r[5:9]).T+XY[j]; NN=q[1]@rot(r[5:9]).T
                dt=NN@nn; d=(P.mean(1)-c)@nn; h=np.cross([0,0,1],nn); h/=np.linalg.norm(h); u=(P-c)@h; z=P[...,2]-c[2]
                ok=(abs(dt)>.97)&(abs(d)<1.5)&(u.min(1)<p['w']*.25)&(u.max(1)>-p['w']*.25)&(z.min(1)<p['h']*.25)&(z.max(1)>-p['h']*.25)&(np.ptp(u,axis=1)>2)&(np.ptp(z,axis=1)>2)
                for i in np.where(ok)[0]: res[(p['m'],n,tuple(c.round(0)))].append((round(float(d[i]),3),m,q[2][i],'same' if dt[i]>0 else 'opp'))
run(); pickle.dump(dict(res),open('gap2.pkl','wb'))
for k,v in sorted(res.items(),key=str): print(k,ide.get(k[0],['?']*3)[2],[(x,ide.get(x[1],['?']*3)[2]) for x in sorted(set(v),key=lambda x:abs(x[0]))[:5]])
