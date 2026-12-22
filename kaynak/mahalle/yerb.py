"""python yerb.py part of: scenes of the hiding places with the figure in them + cameras; the open side is found with rays in the collision world"""
import sys,json,os,math,shutil,numpy as np
k,n=int(sys.argv[1]),int(sys.argv[2]); from carp import *; from sahne import build
L=json.load(open('sec.json')); F=np.load('../figur/fig.npz'); shutil.copy('../figur/tfg_figur.png','tfg_figur.png')
for a in L:
    if a['i']%n!=k: continue
    x,y,z=a['x'],a['y'],a['z']; w=W(x,y,z,34); g=w.ground(x,y,z+.3,.6,2.); gz=g[0] if g else z; D=[]
    for i in range(48):
        t=i*2*math.pi/48; d=(math.sin(t),math.cos(t),0); r=min(w.ray((x,y,gz+h),d)[0] for h in(.35,.9,1.5)); D.append(min(r,14.))
    S=[sum(D[(i+j)%48]*(3-abs(j)) for j in(-2,-1,0,1,2)) for i in range(48)]; i=int(np.argmax(S)); t=i*2*math.pi/48; c=max(1.6,min(4.2,D[i]-.5)); f=max(2.2,min(12.5,D[i]-.5))
    a['gz']=round(float(gz),3); a['h']=round((-math.degrees(t))%360,1); a['open']=[round(v,1) for v in D[::6]]
    o='y%02d'%a['i']; build(o,(x,y),190,zr=(z-90,z+90),cut=60); q=dict(np.load(o+'.npz')); m=len(q['files']); s=a['i']//10; co,si=math.cos(math.radians(a['h'])),math.sin(math.radians(a['h'])); P=F[f'P{s}'].reshape(-1,3)@np.array([[co,-si,0],[si,co,0],[0,0,1]]).T+np.array([x,y,gz])
    q[f'P{m}']=P.reshape(-1,3,3).astype('f4'); q[f'U{m}']=F[f'U{s}'].reshape(-1,3,2).astype('f4'); b=F[f'C{s}'].reshape(-1); b=np.clip(b*(255 if b.max()<=2 else 1),0,255); q[f'K{m}']=np.c_[b,b,b,np.full(len(b),255.)].reshape(-1,3,4).astype('f4'); q[f'M{m}']=np.array([255,255,255,255,0]); q['files']=np.append(q['files'],'tfg_figur.png'); np.savez(o+'.npz',**q)
    e=lambda r,h:[x+math.sin(t)*r,y+math.cos(t)*r,gz+h]; a['cams']=[[o+'a',e(c,1.5),[x,y,gz+.3],60],[o+'b',e(f,1.7),[x,y,gz+.6],70]]
json.dump([a for a in L if a['i']%n==k],open(f'yr/k{k}.json','w'))
