"""final corner colours of every part: final.npz with P,U,C (0-255, 4 channels)"""
import numpy as np
z=np.load('room.npz'); L=np.load('light.npz'); K=[str(k).split('|') for k in z['keys']]; o={'keys':z['keys']}; W={}
GAIN,AMB=1.75,np.array([.066,.056,.080])
lit=[i for i,k in enumerate(K) if f'C{i}' in L.files]; P=np.concatenate([z[f'P{i}'] for i in lit]); C=np.concatenate([L[f'C{i}'] for i in lit]); N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); A=np.linalg.norm(N,axis=1,keepdims=True); N=N/A
key=np.c_[np.round(P.reshape(-1,3)/.004),np.repeat(np.round(N*3),3,0)].astype(int); _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); w=np.repeat(A[:,0],3); n=inv.max()+1     # same corner, same side: one colour
M=np.stack([np.bincount(inv,w*C.reshape(-1,3)[:,c],n)/np.bincount(inv,w,n) for c in range(3)],1)[inv].reshape(-1,3,3); C=(np.clip(M*GAIN+AMB,0,1))**(1/2.2); k=0
for i in lit: m=len(z[f'P{i}']); W[i]=C[k:k+m]; k+=m
for i,(m,t,kd) in enumerate(K):
    P=z[f'P{i}']; n=len(P); kd=int(kd); a=np.full((n,3,1),1.); c=np.ones((n,3,3))
    if i in W: c=W[i]
    if kd==4 and m=='oda': c=np.repeat((z['tile_oda']/255.)[:,None],2,0)*(.22+.45*c)
    if kd==5: c=np.repeat((z['tile_'+m]/255.)[:,None],2,0).repeat(3,1)
    if kd==6: N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); N/=np.linalg.norm(N,axis=1,keepdims=True); c=np.clip(.62+.28*N[:,2]+.16*np.abs(N[:,0]),.3,1)[:,None,None]*np.ones((n,3,3)) if m!='cark' else c*.95
    if t in('tev_figur','tev_manken'):        # soft light on the little figures: from above and from the room
        N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); _,v=np.unique(np.round(P.reshape(-1,3),4),axis=0,return_inverse=True); v=v.ravel(); S=np.zeros((v.max()+1,3)); np.add.at(S,v,np.repeat(N,3,0)); S/=np.maximum(np.linalg.norm(S,axis=1,keepdims=True),1e-12); S=S[v].reshape(-1,3,3); c=np.clip(.70+.20*S[...,2]+(.14*S[...,1] if t=='tev_figur' else -.20*S[...,1]+.05*S[...,0]),.4,1)[...,None]*np.array([1.,.97,1.])
    if kd==3: a[:]=.09
    if n and c.shape[1]==1: c=c.repeat(3,1)
    o[f'P{i}'],o[f'U{i}'],o[f'C{i}']=P,z[f'U{i}'],(np.concatenate([c,a],-1)*255+.5).clip(0,255).astype('u1')
v=np.concatenate([o[f'C{i}'][...,:3].ravel() for i in W]); print('mean',v.mean().round(1),'10/50/90',np.percentile(v,[10,50,90])); np.savez('final.npz',**o)
