"""game-like hair test: triangles in file/random order, every pixel with alpha>1/255 writes depth; background pure magenta/white"""
import warnings; warnings.filterwarnings('ignore')
import sys,numpy as np, verify as v; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
def rast(a):
    parts,yaw,sz,c,sc,seed=a; W=H=sz; col=np.full((H,W,3),255.); col[...,1]=0; zb=np.full((H,W),-1e9); t=np.radians(yaw); R=np.array([[np.cos(t),np.sin(t),0],[-np.sin(t),np.cos(t),0],[0,0,1]]); r=np.random.default_rng(seed)
    for V,N,uv,tri,tex in parts:
        P=(V-c)@R.T; x=W/2+P[:,0]*sc; y=H/2-P[:,2]*sc; z=P[:,1]; h,w=tex.shape[:2]; n=N@R.T; s=np.clip(.6+.5*n[:,1],.3,1.1); T=tri[r.permutation(len(tri))] if seed else tri
        for q in T:
            X,Y=x[q],y[q]; x0,x1,y0,y1=max(int(X.min()),0),min(int(X.max())+2,W),max(int(Y.min()),0),min(int(Y.max())+2,H)
            if x0>=x1 or y0>=y1: continue
            d=(X[1]-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(Y[1]-Y[0])
            if abs(d)<1e-9: continue
            gx,gy=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); b=((gx-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(gy-Y[0]))/d; g=((X[1]-X[0])*(gy-Y[0])-(gx-X[0])*(Y[1]-Y[0]))/d; m=(b>=0)&(g>=0)&(b+g<=1); zz=z[q[0]]*(1-b-g)+z[q[1]]*b+z[q[2]]*g; m&=zz>zb[y0:y1,x0:x1]
            if not m.any(): continue
            w3=np.stack([1-b-g,b,g],-1)[m]; u=w3@uv[q]; fx=(u[:,0]%1)*w-.5; fy=np.clip(u[:,1],0,1)*h-.5; i0=np.floor(fx).astype(int); j0=np.floor(fy).astype(int); a=(fx-i0)[:,None]; e=(fy-j0)[:,None]; tx=lambda j,i:tex[np.clip(j,0,h-1),i%w].astype(float); t_=(tx(j0,i0)*(1-a)+tx(j0,i0+1)*a)*(1-e)+(tx(j0+1,i0)*(1-a)+tx(j0+1,i0+1)*a)*e; al=t_[:,3:]/255; k=al[:,0]>1/255; jy,ix=np.nonzero(m); jy=jy[k]+y0; ix=ix[k]+x0; sh=(w3@s[q])[k,None]; col[jy,ix]=col[jy,ix]*(1-al[k])+t_[k,:3]*sh*al[k]; zb[jy,ix]=zz[m][k]
    return col.clip(0,255).astype('u1')
if __name__=='__main__':
    v.GG=v.load(); p=v.parts(); p=[p[1],p[3]]; c=np.array((0,.03,.70)); Y=(0,60,120,180,240,300)
    with ProcessPoolExecutor(6) as ex: I=list(ex.map(rast,[(p,y,520,c,2100,1) for y in Y]))
    o=Image.new('RGB',(1560,1040)); [o.paste(Image.fromarray(i),((k%3)*520,(k//3)*520)) for k,i in enumerate(I)]; o.save(sys.argv[1])
