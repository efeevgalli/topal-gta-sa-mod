"""light + kind -> corner colours for day and night; writes the final model data and two scenes for looking at it"""
import numpy as np,sys
n=sys.argv[1] if len(sys.argv)>1 else 'ev'; z=np.load(n+'.npz'); D=np.load(n+'_gun.npz'); N=np.load(n+'_gece.npz'); K=[k.split('|') for k in z['keys']]; o=dict(keys=z['keys'])
def soft(P,c):
    """same corner, same direction -> same light"""
    nr=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); nr/=np.linalg.norm(nr,axis=1)[:,None]; q=np.c_[np.round(P.reshape(-1,3)*200),np.repeat(np.round(nr*4),3,0)]; _,inv=np.unique(q,axis=0,return_inverse=True); inv=inv.ravel(); s=np.zeros((inv.max()+1,3)); np.add.at(s,inv,c.reshape(-1,3)); return (s/np.bincount(inv)[:,None])[inv].reshape(-1,3,3)
f=lambda x,k,b:255*(1-np.exp(-np.maximum(x,0)*k))+b
for i,(m,t,k) in enumerate(K):
    P=z[f'P{i}']; o[f'P{i}'],o[f'U{i}']=P,z[f'U{i}']; s=(len(P),3,3); al=np.full((len(P),3,1),255.)
    if k in'04': d=f(soft(P,D[f'C{i}']),1.9 if n=='icev' else 1.25,6); g=f(soft(P,N[f'C{i}']),1.9 if n=='icev' else 2.2,9)
    elif k=='1': d=np.full(s,190.); g=np.full(s,255.)
    elif k=='5': d=np.full(s,140.); g=np.full(s,250.)
    if t=='cji_manzara': d=np.full(s,250.); g=np.full(s,1.)*np.array([44,52,86])
    if t=='cji_tv': d=np.full(s,185.); g=np.full(s,215.)
    if k in'0145': pass
    else: d=np.full(s,150.); g=np.full(s,46.); al[:]=64
    o[f'D{i}']=np.concatenate([np.clip(d,0,255),al],2); o[f'N{i}']=np.concatenate([np.clip(g,0,255),al],2)
np.savez(n+'_son.npz',**o)
for nm,q in(('gun','D'),('gece','N')):
    for lod in(0,1):
        L=[i for i,(m,t,k) in enumerate(K) if m.endswith('lod')==bool(lod)]; v=dict(files=np.array([f'tx/{K[i][1]}.png' for i in L]))
        for j,i in enumerate(L): v[f'P{j}'],v[f'U{j}'],v[f'K{j}'],v[f'M{j}']=o[f'P{i}'],o[f'U{i}'],o[f'{q}{i}'],np.array([255,255,255,255,int(K[i][2]=='3')])
        np.savez(f'{n}_{nm}{"_lod" if lod else ""}_g.npz',**v)
print({q:np.percentile(np.concatenate([o[f'{q}{i}'][...,:3].mean(2).ravel() for i,k in enumerate(K) if k[2] in'04']),[10,50,90]).round() for q in'DN'})
