# -*- coding: utf-8 -*-
"""vehicle models: read, unfold the painted panels on a new picture (shape untouched), write back, render"""
import sys,os,struct,pickle,numpy as np,cv2; sys.path[:0]=['..','../city']
from idx import toc,rd; from txdlib import textures,decode,chunks; from PIL import Image
tc=toc(); G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/'
BOX={0x10,0x1A,0x0E,0x0F,0x08,0x07,0x06,0x14,0x03}
def parse(b,o,e):
    L=[]
    while o+12<=e:
        t,s,v=struct.unpack_from('<III',b,o)
        if o+12+s>e or (t==0 and s==0): break
        L.append([t,v,parse(b,o+12,o+12+s) if t in BOX else bytes(b[o+12:o+12+s])]); o+=12+s
    return L
def dump(L): return b''.join((lambda d:struct.pack('<III',t,len(d),v)+d)(dump(x) if isinstance(x,list) else x) for t,v,x in L)
def kid(n,t): return [c for c in n[2] if c[0]==t]
def cstr(x): return x.split(b'\0')[0].decode('latin1')
def pad(s): s=s.encode('latin1')+b'\0'; return s+b'\0'*(-len(s)%4)
class Geo: pass
def geo(n):
    g=Geo(); g.node=n; d=kid(n,1)[0][2]; g.f,g.nt,g.nv,g.nm=struct.unpack_from('<IIII',d,0); p=16; assert not g.f&8 and not g.f>>24,hex(g.f); g.nuv=(g.f>>16)&255
    g.uv=[]
    for _ in range(g.nuv): g.uv.append(np.frombuffer(d,'<f4',2*g.nv,p).reshape(-1,2).copy()); p+=8*g.nv
    t=np.frombuffer(d,'<u2',4*g.nt,p).reshape(-1,4); g.tri=np.stack([t[:,1],t[:,0],t[:,3]],1).astype(int); g.mat=t[:,2].astype(int); p+=8*g.nt
    g.sph=d[p:p+16]; hv,hn=struct.unpack_from('<II',d,p+16); p+=24; g.V=np.frombuffer(d,'<f4',3*g.nv,p).reshape(-1,3).copy(); p+=12*g.nv; g.N=np.frombuffer(d,'<f4',3*g.nv,p).reshape(-1,3).copy() if hn else None; p+=12*g.nv if hn else 0
    assert hv==1 and p==len(d),(hv,p,len(d)); g.M=[]
    for m in kid(kid(n,8)[0],7):
        tx=kid(m,6); g.M.append([m,tuple(kid(m,1)[0][2][4:8]),cstr(kid(tx[0],2)[0][2]).lower() if tx else None])
    return g
def ungeo(g):
    """write the changed geometry back into its node (plain triangle lists)"""
    nv=len(g.V); t=np.zeros((len(g.tri),4),'<u2'); t[:,0],t[:,1],t[:,2],t[:,3]=g.tri[:,1],g.tri[:,0],g.mat,g.tri[:,2]
    d=struct.pack('<IIII',g.f&~1,len(g.tri),nv,g.nm)+b''.join(u.astype('<f4').tobytes() for u in g.uv)+t.tobytes()+g.sph+struct.pack('<II',1,int(g.N is not None))+g.V.astype('<f4').tobytes()+(g.N.astype('<f4').tobytes() if g.N is not None else b''); kid(g.node,1)[0][2]=d
    for x in kid(g.node,3)[0][2]:
        if x[0]==0x50E:
            o=x[2]; _,n,_=struct.unpack_from('<III',o,0); p=12; order=[]
            for _ in range(n): c,m=struct.unpack_from('<II',o,p); order.append(m); p+=8+4*c
            out=b''; tot=0; k=0
            for m in order:
                q=g.tri[g.mat==m].reshape(-1)
                if not len(q): continue
                out+=struct.pack('<II',len(q),m)+q.astype('<u4').tobytes(); tot+=len(q); k+=1
            x[2]=struct.pack('<III',0,k,tot)+out
        elif x[0]==0x253F2FD: assert len(x[2])==4 and x[2]==b'\0'*4,('colours per corner',len(x[2]))
def paint_mat(M): # is this material painted bodywork?
    c,n=M[1],M[2]; return n is not None and (n.startswith(('vehiclegrunge','remap','polmavbody')) or n in('vehiclepoldecals128','topfun92decals128','swatvan92num128b','fbitruck92decalsa64','polmav92sadecal64','polmav92decal64b','securica92decal128'))
class Car:
    def __init__(s,m):
        s.m=m; b=rd(m+'.dff',tc); s.tree=parse(b,0,len(b)); cl=s.tree[0]; assert cl[0]==0x10; fl=kid(cl,0x0E)[0]; d=kid(fl,1)[0][2]; n,=struct.unpack_from('<I',d,0); s.fr=[]
        ex=kid(fl,3)
        for i in range(n):
            a=struct.unpack_from('<12fiI',d,4+56*i); R=np.array(a[:9]).reshape(3,3); p=np.array(a[9:12]); nm=[cstr(x[2]+b'\0') for x in ex[i][2] if x[0]==0x253F2FE]; par=a[12]
            if par>=0: R0,p0=s.fr[par][1:3]; p=p@R0+p0; R=R@R0
            s.fr.append((nm[0].lower() if nm else '',R,p))
        s.geos=[geo(x) for x in kid(kid(cl,0x1A)[0],0x0F)]; s.at=[]
        for a in kid(cl,0x14): f,g=struct.unpack_from('<II',kid(a,1)[0][2],0); s.at.append((s.fr[f][0],s.fr[f][1],s.fr[f][2],s.geos[g]))
        s.tx=rd(m+'.txd',tc)
    def shown(s,n,extra=True): return not n.endswith(('_dam','_vlo')) and not n.startswith(('ug_','wheel')) and (extra or not n.startswith(('extra','misc')))
    def unfold(s,w=1024,h=1024,pxm=None,name=None):
        """new picture layout: left, right, roof side by side in metres; corners shared by two sides are doubled"""
        s.w,s.h=w,h; T=[]
        for n,R,p,g in s.at:
            P=g.V@R+p; q=P[g.tri]; nr=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); L=np.linalg.norm(nr,axis=1,keepdims=True); nr=nr/np.maximum(L,1e-12)
            if g.N is not None: vn=(g.N@R)[g.tri].mean(1); sg=np.sign((vn*nr).sum(1,keepdims=True)); nr=nr*np.where(sg==0,1,sg)
            use=np.array([paint_mat(g.M[k]) for k in g.mat]); T.append((n,g,P,q,nr,use,q.mean(1)))
        S=np.concatenate([t[3][t[5]].reshape(-1,3) for t in T if s.shown(t[0])]); s.lo,s.hi=S.min(0),S.max(0); lo,hi=s.lo,s.hi; c=(lo+hi)/2; X,Y,Z=hi-lo; m=.03; Z2=Z+2*m; X2=X+2*m; Y2=Y+2*m
        k=min(w/Y2,w/(2*X2),h/(3*Z2+X2)); k=min(k,pxm or 1e9); s.k=k
        # chart: picture place of its upper left corner (px), metre axes
        s.ch=dict(L=(0,0,Y2,Z2),R=(0,Z2,Y2,Z2),T=(0,2*Z2,Y2,X2),F=(0,2*Z2+X2,X2,Z2),B=(X2,2*Z2+X2,X2,Z2))
        s.un=dict(L=lambda p:(hi[1]+m-p[...,1],hi[2]+m-p[...,2]),R=lambda p:(p[...,1]-lo[1]+m,hi[2]+m-p[...,2]),T=lambda p:(hi[1]+m-p[...,1],hi[0]+m-p[...,0]),F=lambda p:(hi[0]+m-p[...,0],hi[2]+m-p[...,2]),B=lambda p:(p[...,0]-lo[0]+m,hi[2]+m-p[...,2]))
        s.pos=np.zeros((h,w,3),'f4'); s.cov=np.zeros((h,w),'u1'); s.part=np.full((h,w),-1,'i2'); s.key=np.zeros((h,w),'u1'); s.dep=np.full((h,w),-9.,'f4'); s.ouv=np.full((h,w,2),np.nan,'f4'); s.names=[t[0] for t in T]; s.side=np.full((h,w),'',dtype='U1')
        for c_,(x,y,a,b) in s.ch.items(): s.side[int(y*k):int((y+b)*k),int(x*k):int((x+a)*k)]=c_
        yy,xx=np.mgrid[0:h,0:w]; yy=(yy+.5)/k; xx=(xx+.5)/k
        nm=name or 'topal_'+s.m; s.tex=nm; done={}
        for ti,(n,g,P,q,nr,use,ce) in enumerate(T):
            if id(g) in done: continue
            done[id(g)]=1; ax=np.abs(nr)*[1.,.92,.9]; d=ax.argmax(1); sd=np.where(d==0,np.where(nr[:,0]<0,'L','R'),np.where(d==2,'T',np.where(nr[:,1]>0,'F','B')))
            inner=((d==2)&(nr[:,2]<0))|((d==0)&(nr[:,0]*(ce[:,0]-c[0])<0))|((d==1)&(nr[:,1]*(ce[:,1]-c[1])<0)); sd=np.where(inner,'X',sd)
            t0=g.tri.copy(); new={}; V,N=list(g.V),(list(g.N) if g.N is not None else None); U=[list(u) for u in g.uv]; keepers=set(g.tri[~use].reshape(-1).tolist()); owner={}
            for i in np.flatnonzero(use):
                for j in range(3):
                    v=int(g.tri[i,j]); key=(v,sd[i])
                    if key not in new:
                        if v in keepers or v in owner: V.append(g.V[v]); [u.append(u0[v]) for u,u0 in zip(U,g.uv)]; (N.append(g.N[v]) if N is not None else None); new[key]=len(V)-1
                        else: owner[v]=1; new[key]=v
                        x,y=(0,0)
                        if sd[i]=='X': a=np.array([w-5.,h-5.])
                        else: cx,cy,_,_=s.ch[sd[i]]; u_,v_=s.un[sd[i]](P[v]); a=np.array([(cx+u_)*k,(cy+v_)*k]).clip(1,[w-2,h-2])
                        U[0][new[key]]=a/[w,h]
                    g.tri[i,j]=new[key]
                if sd[i]!='X' and s.shown(n):
                    cx,cy,_,_=s.ch[sd[i]]; u_,v_=s.un[sd[i]](q[i]); A=np.stack([(cx+u_)*k,(cy+v_)*k],1); x0,y0=np.floor(A.min(0)).astype(int).clip(0); x1,y1=np.ceil(A.max(0)).astype(int)+1; x1,y1=min(x1,w),min(y1,h); dt=(A[1,0]-A[0,0])*(A[2,1]-A[0,1])-(A[2,0]-A[0,0])*(A[1,1]-A[0,1])
                    if abs(dt)<1e-7 or x0>=x1 or y0>=y1: continue
                    XX,YY=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); b1=((XX-A[0,0])*(A[2,1]-A[0,1])-(A[2,0]-A[0,0])*(YY-A[0,1]))/dt; b2=((A[1,0]-A[0,0])*(YY-A[0,1])-(XX-A[0,0])*(A[1,1]-A[0,1]))/dt; b0=1-b1-b2; kk=(b0>-.01)&(b1>-.01)&(b2>-.01)
                    if not kk.any(): continue
                    B=np.stack([b0[kk],b1[kk],b2[kk]],1); r,cc=np.nonzero(kk); r+=y0; cc+=x0; p=B@q[i]; dp={'L':-p[:,0],'R':p[:,0],'T':p[:,2],'F':p[:,1],'B':-p[:,1]}[sd[i]]; o=(s.cov[r,cc]==0)|(dp>s.dep[r,cc]); r,cc=r[o],cc[o]; s.dep[r,cc]=dp[o]; s.cov[r,cc]=1; s.pos[r,cc]=p[o]; s.part[r,cc]=ti; s.ouv[r,cc]=(B@g.uv[0][t0[i]])[o] if (g.M[g.mat[i]][2] or '').startswith('remap') else np.nan; col=g.M[g.mat[i]][1][:3]; s.key[r,cc]={(60,255,0):1,(255,0,175):2,(0,255,255):3,(255,0,255):4}.get(col,0)
            g.V=np.array(V,'f4'); g.N=np.array(N,'f4') if N is not None else None; g.uv=[np.array(u,'f4') for u in U]; assert len(g.V)<65535
            for k_ in range(len(g.M)):
                if paint_mat(g.M[k_]): s.setmat(g.M[k_],(255,255,255,255),nm)
        # texels outside the bodywork: nearest known place, so that the colours run on
        _,ix=cv2.distanceTransformWithLabels((s.cov==0).astype('u1'),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); r,cc=np.nonzero(s.cov); tb=np.zeros(ix.max()+1,int); tb[ix[r,cc]]=np.arange(len(r)); q=tb[ix]; s.key2=s.key[r[q],cc[q]]
        # exact place along the two picture axes; only the depth is guessed
        s.X=s.pos[r[q],cc[q],0]; s.Y=s.pos[r[q],cc[q],1]; s.Z=s.pos[r[q],cc[q],2]
        for c_,(x,y,_,_) in s.ch.items():
            a=s.side==c_; u_=xx[a]-x; v_=yy[a]-y
            if c_=='L': s.Y[a]=hi[1]+m-u_; s.Z[a]=hi[2]+m-v_
            if c_=='R': s.Y[a]=u_+lo[1]-m; s.Z[a]=hi[2]+m-v_
            if c_=='T': s.Y[a]=hi[1]+m-u_; s.X[a]=hi[0]+m-v_
            if c_=='F': s.X[a]=hi[0]+m-u_; s.Z[a]=hi[2]+m-v_
            if c_=='B': s.X[a]=u_+lo[0]-m; s.Z[a]=hi[2]+m-v_
        return s
    def setmat(s,M,col=None,tex=None):
        m=M[0]; st=kid(m,1)[0]; d=bytearray(st[2])
        if col is not None: d[4:8]=bytes(col); M[1]=tuple(col)
        st[2]=bytes(d)
        if tex is not None: t=kid(m,6)[0]; S=[x for x in t[2] if x[0]==2]; S[0][2]=pad(tex); S[1][2]=pad(''); f=kid(t,1)[0]; v,=struct.unpack('<I',f[2][:4]); f[2]=struct.pack('<I',(v&~0xFF)|6)+f[2][4:]; M[2]=tex.lower()
    def recolour(s,f):
        """small painted trims that keep their own picture: f(colour, picture) -> new colour or None"""
        for g in s.geos:
            for M in g.M:
                c=f(M[1],M[2])
                if c is not None: s.setmat(M,tuple(int(v) for v in c)+((255,) if len(c)==3 else ()))
    def dff(s):
        for g in s.geos: ungeo(g)
        return dump(s.tree)
# ---------------- picture store + renderer
_vt=None
def vehtex():
    global _vt
    if _vt is None: b=open(G+'models/generic/vehicle.txd','rb').read(); _vt={t['name'].lower():np.array(decode(b,t)) for t in textures(b)}
    return _vt
def carcols(m):
    L=open(G+'data/carcols.dat',encoding='latin1').read().splitlines(); C=[]; on=0; r=None
    for l in L:
        l=l.split('#')[0].strip()
        if l=='col': on=1; continue
        if l=='end': on=0
        if on and l: C.append(tuple(int(float(v)) for v in l.replace('.',',').split(',')[:3]))
        p=[x.strip() for x in l.replace('\t',' ').split(',')]
        if p[0].lower()==m and len(p)>2: r=[int(x.split()[0]) for x in p[1:] if x.split()]
    r=(r or [1,1])+[1,1]; return [C[i] if i<len(C) else (200,200,200) for i in r[:4]]
def shot(car,yaw=35,pitch=12,size=(520,300),pics=None,cols=None,scale=None,bg=(96,112,128),bike=False,hide=()):
    """z-buffer picture of the whole vehicle; pics: own pictures by name"""
    T=dict(vehtex()); b=car.tx; T.update({t['name'].lower():np.array(decode(b,t)) for t in textures(b)}); T.update({k.lower():np.array(v.convert('RGBA')) for k,v in (pics or {}).items()})
    cols=cols or carcols(car.m); KEY={(60,255,0):cols[0],(255,0,175):cols[1],(0,255,255):cols[2],(255,0,255):cols[3],(255,175,0):(255,255,255),(0,255,200):(255,255,255),(185,255,0):(255,255,255),(255,60,0):(255,255,255)}
    ss=2; Wd,Hg=size[0]*ss,size[1]*ss; img=np.zeros((Hg,Wd,3),'f4'); gr=np.linspace(1.06,.86,Hg)[:,None]; img[:]=np.array(bg)[None,None]; img*=gr[...,None]; zb=np.full((Hg,Wd),-1e9)
    A=[]; D={n:(R,p) for n,R,p in car.fr}; whs=[a for a in car.at if a[0] in('wheel','wheel2')]
    for n,R,p,g in car.at:
        if not car.shown(n,True) and not (n.startswith('wheel_') and 'dummy' not in n) or n in hide: continue
        if n not in('wheel','wheel2'): A.append((R,p,g))
    for n,(R,p) in D.items():
        if n.startswith('wheel_') and n.endswith('_dummy') and whs: Rw=np.eye(3) if '_r' in n else np.diag([-1.,-1.,1.]); A.append((Rw,p,whs[0][3]))
    a=np.radians(yaw); t=np.radians(pitch); Rz=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]); Rx=np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]]); M=Rz.T@Rx.T
    Vs=np.concatenate([g.V@R+p for R,p,g in A])@M; lo,hi=Vs.min(0),Vs.max(0); ce=(lo+hi)/2; sc=scale or min(Wd/(hi[0]-lo[0]),Hg/(hi[2]-lo[2]))*.94; Lt=np.array([-.35,-.55,.75]); Lt=Lt/np.linalg.norm(Lt); jobs=[[],[]]
    for R,p,g in A:
        V=((g.V@R+p)@M-ce); nn=g.N@R@M if g.N is not None else None; scr=np.stack([Wd/2+V[:,0]*sc,Hg/2-V[:,2]*sc,-V[:,1]],1)
        for k,(mm,c,tn) in enumerate(g.M):
            tr=g.tri[g.mat==k]
            if not len(tr): continue
            if tn in('vehiclescratch64','vehicleshatter128') : continue
            col=np.array(KEY.get(c[:3],c[:3]),'f4')/255; al=c[3]/255 if c[3]<240 else 1; tex=T.get(tn) if tn else None; jobs[int(al<1 or (tex is not None and tex[...,3].min()<200))].append((scr,nn,g.uv[0] if g.uv else None,tr,tex,col,al))
    for pas in(0,1):
        for scr,nn,uv,tr,tex,col,al in jobs[pas]:
            sh=np.clip(.60+.52*(nn@Lt),.38,1.12) if nn is not None else np.ones(len(scr)); sp=np.clip((nn@Lt),0,1)**24*.10 if nn is not None else np.zeros(len(scr)); q=scr[tr]; mn=np.floor(q[...,:2].min(1)).astype(int).clip(0); mx=np.ceil(q[...,:2].max(1)).astype(int)+1
            for i in range(len(tr)):
                x0,y0=mn[i]; x1,y1=min(mx[i,0],Wd),min(mx[i,1],Hg)
                if x0>=x1 or y0>=y1: continue
                x,y,z=q[i].T; d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
                if abs(d)<1e-9: continue
                XX=np.arange(x0,x1)[None]+.5; YY=np.arange(y0,y1)[:,None]+.5; b1=((XX-x[0])*(y[2]-y[0])-(x[2]-x[0])*(YY-y[0]))/d; b2=((x[1]-x[0])*(YY-y[0])-(XX-x[0])*(y[1]-y[0]))/d; b0=1-b1-b2; Zz=b0*z[0]+b1*z[1]+b2*z[2]; sub=zb[y0:y1,x0:x1]; m=(b0>=-1e-5)&(b1>=-1e-5)&(b2>=-1e-5)&(Zz>sub)
                if not m.any(): continue
                B=np.stack([b0[m],b1[m],b2[m]],1); s_=B@sh[tr[i]]; h_=B@sp[tr[i]]; A_=np.full(len(B),al)
                if tex is not None and uv is not None:
                    u=B@uv[tr[i]]; th,tw=tex.shape[:2]; c=cv2.remap(tex,((u[:,0]%1)*tw-.5).astype('f4')[None],((u[:,1]%1)*th-.5).astype('f4')[None],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[0].astype('f4'); A_=A_*c[:,3]/255; c=c[:,:3]*col
                else: c=np.broadcast_to(col*255,(len(B),3))
                c=c*s_[:,None]+h_[:,None]*255; yy,xx=np.nonzero(m); yy+=y0; xx+=x0; img[yy,xx]=c*A_[:,None]+img[yy,xx]*(1-A_[:,None]); so=A_>.6; zb[yy[so],xx[so]]=Zz[m][so]
    return Image.fromarray(img.clip(0,255).astype('u1')).resize(size,Image.LANCZOS)
