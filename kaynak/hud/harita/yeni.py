# -*- coding: utf-8 -*-
"""Redraws the city map from the game's own 1536 px map with crisp, antialiased shapes. out: 12x12 tiles of T px"""
import sys,os; N=os.path.dirname(os.path.abspath(__file__)); import numpy as np,cv2; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
SRC=[(255,255,255),(150,148,152),(200,200,200),(38,94,32),(120,132,52),(104,132,176),(222,178,90),(100,80,64),(160,138,116),(70,110,50)]
DST=[(80,50,132),(50,32,88),(64,41,108),(28,78,86),(38,98,98),(22,44,96),(150,104,150),(46,31,82),(58,37,98),(32,86,90)]
ROAD=(208,192,248); CASE=(26,16,50); RAIL=(255,86,170)
def prep():
    a=np.array(Image.open(N+'/orj.png').convert('RGB')).astype('f4'); r,g,b=a[...,0],a[...,1],a[...,2]; mx=a.max(2); lum=a.mean(2)
    sat=mx-a.min(2)
    rail=np.clip((r-np.maximum(g,b)-18)/34,0,1)*(np.maximum(g,b)<62)          # dark red line
    k3=np.ones((3,3),'u1'); core=(mx<52)&(rail<.4)
    # background brightness around the roads: brightest nearby pixel that is not road
    bg=cv2.dilate(np.where(core,0,lum).astype('f4'),np.ones((5,5),'u1')); bg=np.maximum(bg,60)
    near=cv2.dilate(core.astype('u1'),k3)>0
    cov=np.where(near,np.clip(1-lum/bg,0,1),0); cov=np.where(core,np.maximum(cov,np.clip(1-lum/120,.55,1)),cov); cov=np.where(rail>.4,0,cov)
    dirty=(cov>.12)|(rail>.15)
    d=np.stack([((a-np.array(s,'f4'))**2).sum(2) for s in SRC],-1); lab=d.argmin(-1)
    # fringe pixels take the class of the nearest clean pixel
    _,idx=cv2.distanceTransformWithLabels(dirty.astype('u1'),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); tab=np.zeros(idx.max()+1,'i4'); cl=~dirty; tab[idx[cl]]=lab[cl]; lab=np.where(dirty,tab[idx],lab)
    H,W=lab.shape                                                              # crumbs: colours between two areas that were read as a third one
    for it in range(3):
        p=np.pad(lab,2,mode='edge'); cnt=np.stack([cv2.boxFilter((p==i).astype('f4'),-1,(3,3),normalize=False)[2:-2,2:-2] for i in range(len(SRC))]); own=np.take_along_axis(cnt,lab[None],0)[0]
        lab=np.where(own<=3.5,cnt.argmax(0),lab)
    for i in range(len(SRC)):
        n,cc,st,_=cv2.connectedComponentsWithStats((lab==i).astype('u1'),connectivity=8); small=(st[:,4]<(9 if i in(0,2) else 26)); small[0]=False; m=small[cc]
        if m.any():
            _,idx=cv2.distanceTransformWithLabels(m.astype('u1'),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); tab=np.zeros(idx.max()+1,'i4'); tab[idx[~m]]=lab[~m]; lab=np.where(m,tab[idx],lab)
    return cov.astype('f4'),rail.astype('f4'),lab.astype('u1')
P=6; U=8
def tile(q):
    k,T=q; global Z
    if 'Z' not in globals(): z=np.load(N+'/prep.npz'); Z=[np.pad(z[n],P,mode='edge') for n in('c','r','l')]
    y,x=divmod(k,12); sl=np.s_[y*128:y*128+128+2*P,x*128:x*128+128+2*P]; c,r,l=[z[sl] for z in Z]; S=(128+2*P)*U
    up=lambda m,s:cv2.GaussianBlur(cv2.resize(m.astype('f4'),(S,S),interpolation=cv2.INTER_CUBIC),(0,0),s*U)
    ids=np.unique(l); m=np.stack([up(l==i,.55) for i in ids]); a=np.array(DST,'f4')[ids[m.argmax(0)]]
    def soft(v,t): return np.clip((v-t)*U*.9+.5,0,1)[...,None]                 # one step wide edge at the 8x size
    cu,ru=up(c,.45),up(r,.5)
    a=a*(1-soft(cu,.27)*.62)+np.array(CASE,'f4')*soft(cu,.27)*.62               # dark edge that lifts the roads off the ground
    a=a*(1-soft(ru,.36))+np.array(RAIL,'f4')*soft(ru,.36); a=a*(1-soft(cu,.5))+np.array(ROAD,'f4')*soft(cu,.5)
    a=a[P*U:-P*U,P*U:-P*U]; return k,Image.fromarray(cv2.resize(a,(T,T),interpolation=cv2.INTER_AREA).clip(0,255).round().astype('u1'))
def make(T,ks=None):
    np.savez(N+'/prep.npz',**dict(zip('crl',prep()))); ks=list(range(144)) if ks is None else ks
    with ProcessPoolExecutor(8) as ex: return dict(ex.map(tile,[(k,T) for k in ks],chunksize=6))
if __name__=='__main__':
    D=make(512); A=Image.new('RGB',(6144,6144))
    for k,i in D.items(): A.paste(i,(k%12*512,k//12*512))
    A.save(N+'/yeni.png',compress_level=1); A.resize((2048,2048),Image.LANCZOS).save(N+'/yeni_k.png'); A.crop((2048,0,3072,1024)).save(N+'/col.png')
