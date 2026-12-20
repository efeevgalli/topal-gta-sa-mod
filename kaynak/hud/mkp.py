import sys; sys.path.insert(0,'../ui'); import numpy as np, scenes as X, common as C
G='ak47 m4 desert_eagle chromegun micro_uzi sniper rocketla katana bat minigun'.split()
def save(n,Q,cam,at,fov,sun):
    out={}; L=[]
    for k,p in enumerate(Q):
        for c in('V','uv','tri'): out[f'{c}{k}']=np.asarray(p[c])
        if p.get('tex') is not None: out[f'x{k}']=p['tex']
        L.append((0,p['kind'],p['name'],*p['rgb']))
    out['L']=np.array([list(map(str,x)) for x in L]); out['cam']=np.array([*cam,*at,fov,*sun,0],float); np.savez(f'sc/{n}.npz',**out)
if __name__=="__main__": A=C.A; P=C.allanim(); a=P['ped/idle_stance']; M=A.world(a,max(x[1][-1] for x in a.values())*.2); Q=X.put(C.topal(M),(0,0,0),90); H=np.concatenate([p['V'] for p in Q if p['name']=='head']); c=(H.min(0)+H.max(0))/2; print('head',H.min(0),H.max(0)); save('portrait',Q,(c[0]-.40,c[1]+1.75,c[2]+.00),(c[0],c[1],c[2]-.02),15.5,(-.50,1.,.42))
