import sys,os; S='CALISMA'; N=os.path.dirname(os.path.abspath(__file__)); os.chdir(S); sys.path.insert(0,S); ARG=sys.argv[1:]; sys.argv=['x']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import numpy as np,anim as A,gun,gunw; v=gunw.v
from PIL import Image; from concurrent.futures import ProcessPoolExecutor
from dfflib import geos; from txdlib import textures,decode
from parca import parts
def wp(m,old):
    if old=='e': q=gunw.gta3({m+'.dff',m+'.txd'}); b,T=q[m+'.dff'],q[m+'.txd']
    else: b=open(f'{N}/out/{m}.dff','rb').read(); T=open(f'{N}/out/{m}.txd','rb').read()
    ts=[t for t in textures(T)]; im=np.array(decode(T,ts[0]).convert('RGBA')); im[...,3]=255; g=[p for p in parts(b) if p[0]!='gunflash']
    if old[0]=='t':
        th=np.radians(float(old[1:])); u=np.array([.873,-.07,.483]); u/=np.linalg.norm(u); s_=np.cross([0,0,1.],u); s_/=np.linalg.norm(s_); c,si=np.cos(th),np.sin(th); X=np.array([[0,-s_[2],s_[1]],[s_[2],0,-s_[0]],[-s_[1],s_[0],0]]); R=(np.eye(3)+si*X+(1-c)*X@X).T; g=[(a,V@R,NN@R,uv,t) for a,V,NN,uv,t in g]
    return g,im
if __name__=='__main__':
    v.GG=v.load(); L=A.load(); D_,f_=A.img(0); [L.update({k+'/'+q:x for q,x in A.parse(f_[D_[k+'.ifp'][0]:sum(D_[k+'.ifp'])]).items()}) for k in('flame','chainsaw')]; print([k for k in L if 'flame/' in k or 'chainsaw/' in k]); J=[]; COL=int(ARG[1])
    for a in ARG[2:]:
        n,t,m,y,old=a.split(':'); M=A.world(L[n],float(t)); g,im=wp(m,old); R=M[A.ids.index(24)]; hs=[]
        for x in g:
            _,Q,NN,uv,tri=x; P=Q@R[:3,:3]+R[3,:3]; hs.append((P[:,[1,0,2]],(NN@R[:3,:3])[:,[1,0,2]],uv,tri,im))
        J.append((gun.topal(M)+hs,float(y),(420,420),np.array((0,.35,-.05)),190))
    with ProcessPoolExecutor(8) as ex: I=list(ex.map(v.R,J))
    o=Image.new('RGB',(420*COL,420*-(-len(I)//COL))); [o.paste(i,((k%COL)*420,(k//COL)*420)) for k,i in enumerate(I)]; o.save(N+'/rn/'+ARG[0])
