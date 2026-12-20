"""Fit head pose and face controls to measured points in both photos."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from head2 import *
def rot(r):
    a,b,c=r; Z=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]); X=np.array([[1,0,0],[0,np.cos(b),np.sin(b)],[0,-np.sin(b),np.cos(b)]]); Y=np.array([[np.cos(c),0,np.sin(c)],[0,1,0],[-np.sin(c),0,np.cos(c)]]); return Y@X@Z
def proj(P,q,dist=.65):
    Q=(P*[1,-1,1]-C0)@rot(q[:3]).T; k=dist/(dist-Q[:,1]); s=np.exp(q[3]); return np.stack([q[4]+s*k*Q[:,0],q[5]-s*k*Q[:,2]],1),Q
d0=dict(np.load(f'{H}/bl/human.npz')); B=np.load(f'{H}/bl/basis.npz'); V0=B['V'].astype(float); D=B['D'].astype(float); names=list(B['names']); n=len(names)
d0['V']=V0.astype('f4'); lm=landmarks(d0); E=lm['eye']; C0=np.array([0,.11,E]); body=np.nonzero(d0['g_body'])[0]
def near(x,z,fmin=.06,wf=0.):
    p=V0[body]; ok=-p[:,1]>fmin; c=np.hypot(p[:,0]-x,p[:,2]-z)-wf*(-p[:,1]); c[~ok]=9; return body[c.argmin()]
p=V0[body]; m=(np.abs(p[:,2]-(lm['base']+.006))<.006)&(-p[:,1]>.095)&(p[:,0]>0)&(p[:,0]<.024); al=body[m][p[m][:,0].argmax()]; ax,az=V0[al,0],V0[al,2]
print('neutral',{k:round(float(v-E),4) for k,v in lm.items()})
mid={k:near(0,lm[k],wf=.3) for k in('tip','base','upper','mouth','lower','bottom')}
eL,eR=np.nonzero(d0['g_joint-l-eye'])[0],np.nonzero(d0['g_joint-r-eye'])[0]
SX=lambda x,z:(near(x,z),near(-x,z)); aL,aR=SX(ax,az); mL,mR=SX(.0245,lm['mouth'])
I1=[(eR,(425,248),2),(eL,(525,266),2),([mid['tip']],(477,325),4),([mid['base']],(464,343),3),([aR],(440,331),3),([aL],(492,337),4),([mR],(419,378),4),([mL],(488,385),4),([mid['mouth']],(456,381),3),([mid['upper']],(457,371),4),([mid['lower']],(455,396),4),([mid['bottom']],(447,450),4)]
I2=[(eR,(113,94),1.5),(eL,(158,92),1.5),([mid['base']],(145,125),3),([mid['mouth']],(143,140),3),([mid['bottom']],(129,164),3)]
ear=[np.nonzero(d0['g_ears']&(V0[:,0]<0))[0]]
I2+=[(list(ear[0]),(40,93),6)]
K1=[((579,305),4),((569,345),3),((556,375),3),((530,408),5)]; K2=[((172,108),2),((168,126),2)]; KL=[((344,325),4),((349,365),4)]
use=np.unique(np.concatenate([np.ravel(i[0]) for i in I1+I2])); skin=body[(V0[body,2]>E-.15)&(V0[body,2]<E+.03)&(-V0[body,1]>.03)&(np.abs(V0[body,0])<.074)]
def shape(w,idx): return V0[idx]+np.einsum('k,kij->ij',np.maximum(w,0),D[:,1][:,idx])+np.einsum('k,kij->ij',np.maximum(-w,0),D[:,0][:,idx])
pos={v:i for i,v in enumerate(use)}
SW=np.array([.16 if any(k in n_ for k in('prognathism','prominent','mouth-trans-backward','mouth-scale-depth','nose-base','head-scale-depth','cheek-inner','mouth-scale-vert')) else .42 for n_ in names]); W2=1.
def resid(x):
    w=x[12:]; P=shape(w,use); K=shape(w,skin); r=[]
    for q,I,CK,CL in((x[:6],I1,K1,KL),(x[6:12],I2,K2,[])):
        u,_=proj(P,q); ku,_=proj(K,q); s=np.exp(q[3])
        wt=W2 if I is I2 else 1.
        for idx,t,sg in I: r+=list((u[[pos[i] for i in idx]].mean(0)-t)/sg*wt)
        for (cx,cy),sg in CK:                              # far-side outline of the cheek and jaw
            near_=np.exp(-((ku[:,1]-cy)/(.006*s))**2); v=ku[:,0]+np.log(near_+1e-30)*4; a=np.exp((v-v.max())/1.5); r.append(((a*ku[:,0]).sum()/a.sum()-cx)/sg*wt)
        for (cx,cy),sg in CL:                              # near-side outline
            near_=np.exp(-((ku[:,1]-cy)/(.006*s))**2); v=-ku[:,0]+np.log(near_+1e-30)*4; a=np.exp((v-v.max())/1.5); r.append(((a*ku[:,0]).sum()/a.sum()-cx)/sg)
    return np.array(r+list(w/SW)+list(40*np.maximum(np.abs(w)-.9,0))+[(x[1]-.035)/.03,(x[7]-.24)/.05])
x=np.zeros(12+n); x[:6]=[.12,0,.17,np.log(1600),475,257]; x[6:12]=[.6,.1,-.03,np.log(860),136,93]
def lmfit(x,free,it=60):
    mu=1e-1; r=resid(x); c=r@r
    for _ in range(it):
        J=np.zeros((len(r),len(free)))
        for j,k in enumerate(free):
            h=1e-4 if k>=12 or k%6<4 else 1e-2; y=x.copy(); y[k]+=h; J[:,j]=(resid(y)-r)/h
        A=J.T@J; g=J.T@r
        for _t in range(8):
            st=np.linalg.solve(A+mu*np.diag(np.diag(A)+1e-9),-g); y=x.copy(); y[free]+=st; ry=resid(y); cy=ry@ry
            if cy<c: done=c-cy<1e-5*c; x,r,c=y,ry,cy; mu*=.3; break
            mu*=4
        else: break
        if done: break
    return x,c
sg=[(a,b,e) for a in(.12,) for b in(.5,-.5) for e in(.24,)]; best=None
for a,b,e in sg:
    y=x.copy(); y[0]=a; y[6]=b; y[7]=e; y,c=lmfit(y,np.arange(12)); print('start',a,b,e,'->',round(c,1),np.degrees(y[6:9]).round(1)); best=(y,c) if best is None or c<best[1] else best
x,c0=best; W2=.4; x0=x.copy(); x,c1=lmfit(x,np.arange(12+n))
W2=1.; x,_=lmfit(x,np.arange(6,12)); print('pose2 refit',np.degrees(x[6:9]).round(1))
def err(x,q,I):
    u,_=proj(shape(x[12:],use),q); return np.array([np.hypot(*(u[[pos[i] for i in idx]].mean(0)-t)) for idx,t,_ in I])
print('cost',round(c0,1),'->',round(c1,1)); print('photo1 px error before',err(x0,x0[:6],I1).round(1),'mean',err(x0,x0[:6],I1).mean().round(2)); print('photo1 px error after ',err(x,x[:6],I1).round(1),'mean',err(x,x[:6],I1).mean().round(2)); print('photo2 after',err(x,x[6:12],I2).round(1))
print('pose1 deg',np.degrees(x[:3]).round(1),'pose2 deg',np.degrees(x[6:9]).round(1)); w=x[12:]; print({names[i]:round(float(w[i]),2) for i in np.argsort(-np.abs(w))[:22]})
Vf=shape(w,np.arange(len(V0))).astype('f4'); out=dict(d0); out['V']=Vf; np.savez(f'{H}/bl/human_fit.npz',**out); np.savez(f'{H}/bl/fit.npz',x=x,C0=C0)
