"""RenderWare DFF geometry reader (with in-place vertex offsets) and a small z-buffer renderer."""
import struct,numpy as np
from PIL import Image
CON={0x10,0x1A,0x0F,0x14,0x0E,0x03}
def walk(b,o,e):
    while o+12<=e:
        t,s,v=struct.unpack_from('<III',b,o)
        if t==0 or o+12+s>e: break
        yield t,o+12,s
        if t in CON: yield from walk(b,o+12,o+12+s)
        o+=12+s
def geos(b):
    out=[];names=[]
    for t,o,s in walk(b,0,len(b)):
        if t==0x253F2FE: names.append(b[o:o+s].decode('latin1').strip('\0'))
        if t==0x0F:
            p=o+12; fl,nt,nv,nm=struct.unpack_from('<IIII',b,p); p+=16
            if fl&8: p+=4*nv
            nuv=(fl>>16)&255 or (2 if fl&0x80 else 1 if fl&4 else 0)
            uvoff=p; uv=np.frombuffer(b,'<f4',nv*2,p).reshape(-1,2).copy(); p+=8*nv*nuv
            tr=np.frombuffer(b,'<u2',nt*4,p).reshape(-1,4); tri=np.stack([tr[:,1],tr[:,0],tr[:,3]],1).astype(int); mat=tr[:,2].copy(); p+=8*nt
            p+=16; hv,hn=struct.unpack_from('<II',b,p); p+=8
            voff=p; V=np.frombuffer(b,'<f4',nv*3,p).reshape(-1,3).copy(); p+=12*nv
            noff=p; N=np.frombuffer(b,'<f4',nv*3,p).reshape(-1,3).copy() if hn else None
            out.append(dict(uv=uv,tri=tri,mat=mat,V=V,N=N,voff=voff,noff=noff,uvoff=uvoff,nv=nv))
        if t==0x116 and out and 'bi' not in out[-1]:
            nb,nu,mw=b[o],b[o+1],b[o+2]; q=o+4+nu; nv=out[-1]['nv']
            out[-1]['bi']=np.frombuffer(b,'u1',nv*4,q).reshape(-1,4).copy(); out[-1]['bw']=np.frombuffer(b,'<f4',nv*4,q+4*nv).reshape(-1,4).copy()
    return out,names
def normals(V,tri):
    n=np.cross(V[tri[:,1]]-V[tri[:,0]],V[tri[:,2]]-V[tri[:,0]]); N=np.zeros_like(V)
    for k in range(3): np.add.at(N,tri[:,k],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def render(parts,yaw,size,center,scale,bg=(96,112,128),ss=2,light=(.35,.75,.55)):
    """parts: (V,N,uv,tri,RGBA array). Model axes are passed in as right,front,up."""
    W,H=size[0]*ss,size[1]*ss; col=np.zeros((H,W,3),float); col[:]=bg; zb=np.full((H,W),-1e9)
    a=np.radians(yaw); R=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]])
    L=np.array(light,float); L/=np.linalg.norm(L)
    for pas in (0,1):
      for V,N,uv,tri,tex in parts:
        blend=tex[...,3].min()<250
        if blend!=bool(pas): continue
        P=(V-center)@R.T; n=N@R.T; sx=W/2+P[:,0]*scale*ss; sy=H/2-P[:,2]*scale*ss; z=P[:,1]
        sh=np.clip(.62+.5*(n@L),.35,1.12); th,tw=tex.shape[:2]
        for t in tri:
            x,y=sx[t],sy[t]; d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
            if abs(d)<1e-9: continue
            x0,x1=max(int(x.min()),0),min(int(x.max())+2,W); y0,y1=max(int(y.min()),0),min(int(y.max())+2,H)
            if x0>=x1 or y0>=y1: continue
            X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5)
            b1=((X-x[0])*(y[2]-y[0])-(x[2]-x[0])*(Y-y[0]))/d; b2=((x[1]-x[0])*(Y-y[0])-(X-x[0])*(y[1]-y[0]))/d; b0=1-b1-b2
            m=(b0>=-1e-6)&(b1>=-1e-6)&(b2>=-1e-6)
            if not m.any(): continue
            Z=b0*z[t[0]]+b1*z[t[1]]+b2*z[t[2]]; sub=zb[y0:y1,x0:x1]; m&=Z>sub
            if not m.any(): continue
            u=b0*uv[t[0],0]+b1*uv[t[1],0]+b2*uv[t[2],0]; v=b0*uv[t[0],1]+b1*uv[t[1],1]+b2*uv[t[2],1]
            fx=(u[m]%1)*tw-.5; fy=(v[m]%1)*th-.5; ix=np.floor(fx).astype(int); iy=np.floor(fy).astype(int); ax=(fx-ix)[:,None]; ay=(fy-iy)[:,None]
            g=lambda i,j: tex[np.clip(j,0,th-1),np.clip(i,0,tw-1)].astype(float)
            c=(g(ix,iy)*(1-ax)+g(ix+1,iy)*ax)*(1-ay)+(g(ix,iy+1)*(1-ax)+g(ix+1,iy+1)*ax)*ay
            s=(b0*sh[t[0]]+b1*sh[t[1]]+b2*sh[t[2]])[m][:,None]; al=c[:,3:]/255
            keep=al[:,0]>.04; yy,xx=np.nonzero(m); yy,xx,c,s,al=yy[keep]+y0,xx[keep]+x0,c[keep],s[keep],al[keep]
            col[yy,xx]=np.clip(c[:,:3]*s,0,255)*al+col[yy,xx]*(1-al)
            solid=al[:,0]>.5; zb[yy[solid],xx[solid]]=Z[m][keep][solid]
    return Image.fromarray(col.astype('u1')).resize(size,Image.LANCZOS)
