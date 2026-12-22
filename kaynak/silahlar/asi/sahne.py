# -*- coding: utf-8 -*-
"""an enemy is shot: left the game alone, right with the add-on (its real code moves the bones). sahne.py name [-izle]"""
import sys,os,struct,subprocess,io,contextlib; H=os.path.dirname(os.path.abspath(__file__)); N=os.path.dirname(H); S='CALISMA'; ARG=sys.argv[1:]; sys.argv=['x']; os.chdir(S); sys.path[:0]=[S]
with contextlib.redirect_stdout(io.StringIO()): import numpy as np,anim as A,gun,gunw; v=gunw.v
from dfflib import geos,walk,normals; from txdlib import textures,decode; from skel import hanim; from PIL import Image,ImageDraw,ImageFont; from concurrent.futures import ProcessPoolExecutor
G=A.G; FPS=30; WK=int(os.environ.get('WK','5'))
def ped(m,txd):
    b=gunw.gta3({m+'.dff'})[m+'.dff']; ha=hanim(b); g=geos(b)[0][0]
    for t,o,s in walk(b,0,len(b)):
        if t==0x116: nb,nu=b[o],b[o+1]; M=np.frombuffer(b,'<f4',nb*16,o+4+nu+g['nv']*20).reshape(nb,4,4).copy(); break
    M[:,:,3]=[0,0,0,1]; J=np.linalg.inv(M); par=[];st=[];last=-1
    for i,(bid,idx,fl) in enumerate(ha):
        par.append(last)
        if fl&2: st.append(last)
        last=i
        if fl&1: last=st.pop() if st else -1
    T=open(f'{G}/modloader/Topal Dusmanlar/{txd}.txd','rb').read(); im=np.array(decode(T,list(textures(T))[0]).convert('RGBA')); im[...,3]=255
    return dict(g=g,ha=ha,inv=M,J=J,par=par,im=im)
def slerp(a,b,t):
    d=(a*b).sum(-1,keepdims=True); b=np.where(d<0,-b,b); d=np.abs(d).clip(0,.9999); o=np.arccos(d); return (a*np.sin((1-t)*o)+b*np.sin(t*o))/np.sin(o)
def sample(an,t,P,loop=True):
    """local rotations and root place of one moment"""
    ids=[h[0] for h in P['ha']]; Q=np.zeros((len(ids),4)); Q[:,3]=1; L=max(x[1][-1] for x in an.values()); t=t%L if loop else min(t,L); root=None
    for i,b in enumerate(ids):
        if b in an:
            q,tm,tr=an[b]; k=min(np.searchsorted(tm,t),len(tm)-1); j=max(k-1,0); f=0 if k==j else (t-tm[j])/(tm[k]-tm[j]); f=np.clip(f,0,1); Q[i]=slerp(q[j],q[k],f)
            if tr is not None: root=(tr[j]*(1-f)+tr[k]*f) if b==0 or root is None else root
        else: m=P['BL'][i][:3,:3]; w=np.sqrt(max(0,1+m[0,0]+m[1,1]+m[2,2]))/2; Q[i]=[(m[1,2]-m[2,1])/(4*w+1e-9),(m[2,0]-m[0,2])/(4*w+1e-9),(m[0,1]-m[1,0])/(4*w+1e-9),w]
    return Q,root
def run(P,seq,mats,ev):
    """seq: per frame (Q, root z)"""
    nb=len(P['ha']); out=struct.pack('<3i',nb,len(seq),len(ev))+b''.join(struct.pack('<3i',*h) for h in P['ha'])
    for (Q,rt),m in zip(seq,mats):
        a=np.zeros((nb,7),'f4'); a[:,:4]=Q; a[:,4:]=np.array([b[3,:3] for b in P['BL']]); 
        if rt is not None: a[0,4:]=rt
        out+=a.tobytes()+m.astype('f4').tobytes()
    for e in ev: out+=struct.pack('<5i6f',*e)
    import uuid; D_=f'{H}/s{uuid.uuid4().hex[:10]}'; os.makedirs(D_+'/st'); import shutil; [shutil.copy(f'{H}/{x}',f'{D_}/{x}') for x in('host.exe','bones.txt','st/TopalSilah.asi')]; open(D_+'/sahne.in','wb').write(out); r=subprocess.run([D_+'/host.exe',G+'/gta_sa.exe'],cwd=D_,env=os.environ|{'OTHER':'xs'},capture_output=True,text=True); print(r.stdout.strip().splitlines()[-2:]); a=np.fromfile(D_+'/sahne.out','<f4').reshape(len(seq),2,nb,4,4); a[...,3]=[0,0,0,1]; shutil.rmtree(D_); return a
def wep(m):
    b=open(f'{N}/out/{m}.dff','rb').read(); T=open(f'{N}/out/{m}.txd','rb').read(); g,_=geos(b); im=np.array(decode(T,list(textures(T))[0]).convert('RGBA')); return [x for x in g if len(x['tri'])!=20],im
def mesh(P,M,W=None):
    g=P['g']; SM=np.einsum('nij,njk->nik',P['inv'],M); V=np.c_[g['V'],np.ones(len(g['V']))]; NN=g['N'] if g['N'] is not None else normals(g['V'],g['tri']); p=np.zeros((len(V),3)); q=np.zeros((len(V),3))
    for c in range(4): T_=SM[g['bi'][:,c]]; w=g['bw'][:,c:c+1]; p+=w*np.einsum('ni,nij->nj',V,T_)[:,:3]; q+=w*np.einsum('ni,nij->nj',NN,T_[:,:3,:3])
    o=[(p,q,g['uv'],g['tri'],P['im'])]
    if W: R=M[[h[0] for h in P['ha']].index(24)]; o+=[(x['V']@R[:3,:3]+R[3,:3],x['N']@R[:3,:3],x['uv'],x['tri'],W[1]) for x in W[0]]
    return o
def floor(c):
    s=.5; V=[];T=[];U=[]
    for i in range(-5,6):
        for j in range(-5,6): k=len(V); V+=[[i*s,j*s,0],[(i+1)*s,j*s,0],[(i+1)*s,(j+1)*s,0],[i*s,(j+1)*s,0]]; T+=[[k,k+1,k+2],[k,k+2,k+3]]; u=.25 if (i+j)&1 else .75; U+=[[u,.5]]*4
    im=np.zeros((4,4,4),'u1'); im[:,:2]=[74,70,84,255]; im[:,2:]=[58,54,68,255]; V=np.array(V,float); V[:,0]+=round(c[0]); V[:,1]+=round(c[1]); return (V,np.tile([0,0,1.],(len(V),1)),np.array(U),np.array(T),im)
def frames_of(L,P,segs,n,over=()):
    """segs: [start s, animation, loop, blend s, speed]; the root's way forward moves the person. over: partial moves laid on top: [start, animation, length, bones or None]"""
    seq=[];mats=[]; y=0.; last={}
    for k in range(n):
        t=k/FPS; cur=[s for s in segs if s[0]<=t]; Q=None; z=0
        for s in cur[-2:]:
            a=L['ped/'+s[1]]; q,r=sample(a,(t-s[0])*s[4],P,s[2]); r=np.array(r if r is not None else (0,0,.02),float)
            w=1 if Q is None else np.clip((t-s[0])/max(s[3],1e-6),0,1)
            if s is cur[-1]:
                yy=r[1]; p=last.get(id(s)); d=0 if p is None else yy-p; 
                if d<-.3: d=0
                last[id(s)]=yy; y+=d
            Q=q if Q is None else slerp(Q,q,w); z=r[2] if w==1 or s is cur[0] else z*(1-w)+r[2]*w
        for o in over:
            if o[0]<=t<o[0]+o[2]:
                a=L[o[1]] if '/' in o[1] else L['ped/'+o[1]]; q,_=sample(a,min((t-o[0])*o[4],max(x[1][-1] for x in a.values())),P,False); e=t-o[0]; w=min(e/.06,(o[0]+o[2]-t)/.2,1); ids=[h[0] for h in P['ha']]
                for i,b in enumerate(ids):
                    if b in a and b!=0 and (o[3] is None or b in o[3]): Q[i]=slerp(Q[i][None],q[i][None],w)[0]
        seq.append((Q,np.array([0,0,z]))); m=np.eye(4); m[3,:3]=[0,y,1.0]; mats.append(m)
    return seq,mats
UP={2,3,4,5,8,21,22,23,24,25,26,31,32,33,34,35,36}
def view(M,c,yaw,tilt,W,H,sc,bg=(38,34,48)):
    a=np.radians(yaw); b=np.radians(tilt); Rz=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]); F=np.diag([-1.,1,1]); Rx=np.array([[1,0,0],[0,np.cos(b),np.sin(b)],[0,-np.sin(b),np.cos(b)]]); R=(Rx@F@Rz).T
    from dfflib import render
    return render([((V-c)@R,N_@R,u,t,i) for V,N_,u,t,i in M],0,(W,H),np.zeros(3),sc,bg=bg,ss=1,light=(-.35,.65,.75))
SC={}
def scene(name):
    L=A.load(); P=ped('ballas1','ballas1'); P['BL']=[P['J'][i]@np.linalg.inv(P['J'][P['par'][i]]) if P['par'][i]>=0 else P['J'][i].copy() for i in range(len(P['ha']))]; fr=(0,-1,0); D=lambda f,t,w,p,d,v,h:(f,t,w,p,d,*v,*h)
    if name=='govde':          # three rounds of the AK into the chest
        n=105; seq,mats=frames_of(L,P,[[0,'gun_stand',True,0,1]],n,[[-1,'colt45/colt45_fire',99,UP,0]]+[[.5+.23*i,'dam_stomach_frmft',.5 if i==2 else .23,UP,1] for i in range(3)]); w='colt45'; hits=[15,22,29]; ev=[D(0,3,22,0,0,fr,fr)]+[D(f,1,30,3,14,(0.1*(i-1),-.99,-.04),(.08*(i-1),.15,1.30+.05*i)) for i,f in enumerate(hits)]; old=None; yaw,c,sc=50,(0,0,.92),205
    if name=='bacak':          # running, hit in the leg
        n=165; f=33; over=[[f/FPS,'dam_legr_frmft',.7,None,1]]; o1=frames_of(L,P,[[0,'run_gang1',True,0,1]],n,over); seq,mats=frames_of(L,P,[[0,'run_gang1',True,0,1],[(f+1)/FPS,'ko_skid_back',False,.13,1],[(f+1)/FPS+1.55,'getup_front',False,.15,1.15],[(f+1)/FPS+2.75,'run_gang1',True,.25,.85]],n); w='ak47'; ev=[D(0,3,30,0,0,fr,fr),D(f,1,30,8,30,(0,-1,-.05),(-.12,.1,.55))]; old=o1; yaw,c,sc=62,(0,None,.85),190
    if name=='kafa':           # a head shot with the big pistol
        n=100; f=24; seq,mats=frames_of(L,P,[[0,'gun_stand',True,0,1],[(f+1)/FPS,'ko_shot_face',False,.08,1]],n); old=(seq,[m.copy() for m in mats]); vy=0; vz=0; yy=0; zz=0
        for k in range(f+1,n):
            if k==f+1: vy,vz=-4.2/70*50,4.2*.45/70*50
            else: vz-=9.8*.0333; 
            zz=max(0,zz+vz*.0333); 
            if zz==0: vz=0; vy*=.80
            yy+=vy*.0333; mats[k]=mats[k].copy(); mats[k][3,1]+=yy; mats[k][3,2]+=zz
        w='colt45'; ev=[D(0,3,22,0,0,fr,fr),D(f,1,24,9,200,(0,-1,.02),(.03,.1,1.68))]; yaw,c,sc=70,(0,None,.8),150
    a=run(P,seq,mats,ev); b=run(P,*old,[]) if old else a; return P,a,b,n,w,yaw,c,sc,mats,(old[1] if old else mats),ev
def job(q):
    P,M,W,c,yaw,sc,w,h=q; return np.array(view(mesh(P,M,W)+[floor(c)],np.array(c,float),yaw,16,w,h,sc))
def main(name,only=None):
    P,a,b,n,w,yaw,c,sc,m1,m0,ev=scene(name); W=wep(w); J=[]; k_=range(n) if not only else only; WW,HH=400,470
    for k in k_:
        c1=(c[0],m1[k][3,1] if c[1] is None else c[1],c[2]); c0=(c[0],m0[k][3,1] if c[1] is None else c[1],c[2]); 
        if name=='kafa': g=lambda m:np.convolve(np.pad([x[3,1] for x in m],12,'edge'),np.ones(25)/25,'valid')[k]; c1=(0,g(m1)*.95-.35,.8); c0=(0,g(m0)*.95-.35,.8)
        J+=[(P,b[k,0],W,c0,yaw,sc,WW,HH),(P,a[k,1],W,c1,yaw,sc,WW,HH)]
    with ProcessPoolExecutor(WK) as ex: I=list(ex.map(job,J,chunksize=4))
    return I,list(k_),ev
if __name__=='__main__':
    nm=ARG[0]; ks=[int(x) for x in ARG[1].split(',')] if len(ARG)>1 else None; I,k_,ev=main(nm,ks)
    if ks:
        o=np.concatenate([np.concatenate([I[2*i],I[2*i+1]],0) for i in range(len(ks))],1); Image.fromarray(o.astype('u1')).resize((int(o.shape[1]*.55),int(o.shape[0]*.55)),Image.LANCZOS).save(f'{N}/rn/s_{nm}.png'); print(o.shape)
    else: np.save(f'{N}/rn/s_{nm}.npy',np.array(I).astype('u1')); print('frames',len(k_))
