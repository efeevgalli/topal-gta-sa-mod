"""Collect the approved model in game space with CJ bone weights -> bl/prep.npz"""
import numpy as np, dress, measure
from dress import *
def near(Q,P,k=4):
    out=[];wt=[]
    for i in range(0,len(Q),400):
        D=((Q[i:i+400,None]-P[None])**2).sum(2); j=np.argpartition(D,k,1)[:,:k]; d=np.take_along_axis(D,j,1); w=1/(d+1e-8); out.append(j); wt.append(w/w.sum(1,keepdims=True))
    return np.vstack(out),np.vstack(wt)
d0=dress.build_all(); d=dict(np.load(f'{H}/bl/human_final.npz')); measure.apply(); X,W,ids,Jp=pose(d); sw=lambda V:np.asarray(V,float)[:,[1,0,2]]
hb=np.flatnonzero(d['g_body']&(X[:,2]>.30)&(np.abs(X[:,1])<.25)); HX=X[hb]; HW=W[hb]
def W_from(P,PX,PW): j,w=near(P,PX); return (PW[j]*w[...,None]).sum(1)
R={}
raw={}
sh=shirt(X,W,ids,Jp,d); raw['shirt']=sh; raw['pants']=pants(X,W,ids,Jp,d); so=shoes(X,W,ids,Jp,d); raw['shoel'],raw['shoer']=so
one=np.zeros(len(ids)); one[ids.index(5)]=1
for n,(P,N,uv,F,T) in d0.items():
    F=np.asarray(F); m,inv=np.unique(F,return_inverse=True); F=inv.reshape(-1,3); P=sw(np.asarray(P)[m]); N=sw(np.asarray(N)[m]); uv=np.asarray(uv,float)[m]
    if n in raw: w=raw[n][1][m]; assert abs(raw[n][0][m]-P).max()<1e-6,n
    elif n=='arms': w=W[m]
    elif n=='collar': w=W_from(P,sh[0],sh[1])
    elif n in('head','cap'): w=W_from(P,HX,HW)
    elif n=='locks': w=W_from(P,HX,HW); w[P[:,2]>.60]=one
    else: w=np.tile(one,(len(P),1))
    w=w/w.sum(1,keepdims=True); R.update({f'{n}_P':P,f'{n}_N':N,f'{n}_uv':uv,f'{n}_F':F,f'{n}_W':w,f'{n}_T':np.asarray(T)})
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); nn=N[F].sum(1); ok=(fn*nn).sum(1)>0; print(n,len(P),len(F),'winding outward %.2f'%ok.mean(),'bones',[(ids[i],round(float(w[:,i].max()),2)) for i in range(len(ids)) if w[:,i].max()>.02])
# ---- extra data for hand and ear textures
DF=d['F']; U=d['U'].astype(float); G0=G(d['V'].astype(float)); body=d['g_body']; bf=DF[body[DF].all(1)]; lut={tuple(f):i for i,f in enumerate(DF)}
hnd=[ids.index(k) for k in(24,25,26,34,35,36)]; af=np.asarray(d0['arms'][3]); ai=np.array([lut[tuple(f)] for f in af]); am=np.unique(af); left=X[:,1]>0
rv=am[~left[am]]; lv=am[left[am]]; Q=G0[rv]*[1,-1,1]; vm=np.arange(len(X)); vm[rv]=lv[near(Q,G0[lv],1)[0][:,0]]; print('mirror error mm',round(1e3*np.linalg.norm(Q-G0[vm[rv]],axis=1).max(),3))
vu={}
for t in ai[left[af].all(1)]:
    for c in range(3): vu.setdefault(int(DF[t,c]),set()).add(tuple(U[t,c].round(6)))
UV=np.zeros((len(af),3,2)); lt={frozenset(int(v) for v in DF[t]):t for t in ai[left[af].all(1)]}; fb=0
for q,(f,t) in enumerate(zip(af,ai)):
    if left[f].all(): UV[q]=U[t]; continue
    g=[int(vm[v]) for v in f]; l=lt.get(frozenset(g))
    if l is not None: w=[int(x) for x in DF[l]]; UV[q]=[U[l][w.index(x)] for x in g]; continue
    fb+=1; op=[sorted(vu[x]) for x in g]; one_=[np.array(x[0]) for x in op if len(x)==1]; ce=np.mean(one_,0) if one_ else np.array(op[0][0]); UV[q]=[min(x,key=lambda y:np.hypot(*(np.array(y)-ce))) for x in op]
print('right-hand corners by fallback',fb); R['arms_UVC']=UV; R['arms_I']=am
hp=sw(d0['head'][0]); hF=np.asarray(d0['head'][3]); ev=np.flatnonzero(d['g_ears']); m=np.unique(hF); P_=hp[m]; j,_=near(P_,X[ev],1); dist=np.linalg.norm(P_-X[ev[j[:,0]]],axis=1); o2=np.where(dist<2e-5,ev[j[:,0]],-1); hf=R['head_F']; isE=(o2[hf]>=0).all(1); er=np.zeros((len(hf),3,2)); le_={frozenset(int(v) for v in DF[t]):t for t in np.flatnonzero(d['g_ears'][DF].all(1))}; off=U[[t for k,t in le_.items() if X[list(k)[0],1]<0]].reshape(-1,2).min(0)-U[[t for k,t in le_.items() if X[list(k)[0],1]>0]].reshape(-1,2).min(0); bad=0
el=ev[X[ev,1]>0]; er_=ev[X[ev,1]<=0]; Qe=G0[er_]*[1,-1,1]; je=near(Qe,G0[el],1)[0][:,0]; em={int(v):int(v) for v in el}; em.update({int(v):int(el[j]) for v,j in zip(er_,je)}); print('ear mirror error mm',round(1e3*np.linalg.norm(Qe-G0[el[je]],axis=1).max(),3))
for q in np.flatnonzero(isE):
    g=[em[int(x)] for x in o2[hf[q]]]; l=le_.get(frozenset(g))
    if l is None: isE[q]=False; bad+=1; continue
    w=[int(x) for x in DF[l]]; er[q]=[U[l][w.index(x)] for x in g]
print('ear triangles',isE.sum(),'lost',bad,'offset',off); R['head_EUV']=er; R['head_ear']=isE; R['head_O']=o2; q=o2>=0; z=R['head_P'][:,2]; t=np.maximum(z-.671,0); R['head_P'][:,2]=np.where(q,z-t+.009*(1-np.exp(-t/.009)),z); print('ear top',z[q].max(),'->',R['head_P'][q,2].max())
I=np.unique(np.concatenate([am[W[am][:,hnd].sum(1)>.2],ev])); rad=np.full(len(X),.016); rad[ev]=.022; np.savez(f'{H}/bl/aoin.npz',V=X,F=bf,N=out_n(X,bf),I=I,R=rad)
rig=np.load(f'{H}/bl/rig.npz'); np.savez(f'{H}/bl/hand.npz',rest=G0,nrest=out_n(G0,bf),X=X,U=U,F=DF,left=left,arm=np.isin(np.arange(len(DF)),ai),nail=d['g_fingernails'][DF].all(1),ear=d['g_ears'][DF].all(1),rigW=rig['W'],rigN=rig['names'],body=body,J=np.array([[G0[d[f'g_joint-l-finger-{f}-{k}']].mean(0) for k in(1,2,3,4)] for f in range(1,6)]),wrist=G0[d['g_joint-l-hand']].mean(0))
np.savez(f'{H}/bl/prep.npz',names=np.array(list(d0)),ids=np.array(ids),**R)
