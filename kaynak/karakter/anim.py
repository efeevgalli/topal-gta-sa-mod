"""Play the game's own animations (ANP3 ifp) on clothing geometry."""
import struct,numpy as np,os
from skel import skel
G='D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas'
def parse(b):
    n,=struct.unpack_from('<I',b,32); o=36; A={}
    for _ in range(n):
        nm=b[o:o+24].split(b'\0')[0].decode('latin1').lower(); nobj,=struct.unpack_from('<I',b,o+24); o+=36; B={}
        for _ in range(nobj):
            ft,nf,bid=struct.unpack_from('<Iii',b,o+24); c={3:5,4:8}[ft]; a=np.frombuffer(b,'<i2',nf*c,o+36).reshape(nf,c).astype(float); B[bid]=(a[:,:4]/4096,a[:,4]/60,a[:,5:]/1024 if ft==4 else None); o+=36+nf*c*2
        A[nm]=B
    return A
def img(names):
    f=open(G+'/anim/anim.img','rb').read(); n,=struct.unpack_from('<I',f,4); D={}
    for i in range(n):
        a,s,_,nm=struct.unpack_from('<IHH24s',f,8+32*i); D[nm.split(b'\0')[0].decode().lower()]=(a*2048,s*2048)
    return D,f
def load():
    A={'ped/'+k:v for k,v in parse(open(G+'/anim/ped.ifp','rb').read()).items()}; D,f=img(0)
    for k in('python','rifle','uzi','colt45','silenced','buddy','shotgun','grenade','tec','knife','baseball'):
        if k+'.ifp' in D: a,s=D[k+'.ifp']; A.update({k+'/'+q:v for q,v in parse(f[a:a+s]).items()})
    return A
def qm(q):
    x,y,z,w=q/np.linalg.norm(q); return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
ids,_,_,J,par=skel('hands')
BL=[J[i]@np.linalg.inv(J[par[i]]) if par[i]>=0 else J[i].copy() for i in range(len(ids))]
def world(anim,t=0.,root=True,T=False):
    M=[]
    for i,b in enumerate(ids):
        L=BL[i].copy()
        if b in anim and not(b==0):
            q,tm,tr=anim[b]; k=min(np.searchsorted(tm,t),len(tm)-1); R=qm(q[k]); L[:3,:3]=R.T if not T else R
        M.append(L@M[par[i]] if par[i]>=0 else L)
    return M
def play(g,M,V=None):
    S=np.array([np.linalg.inv(J[i])@M[i] for i in range(len(ids))]); V=np.c_[g['V'],np.ones(len(g['V']))]; P=np.zeros((len(V),3)); Q=np.zeros((len(V),3))
    for c in range(4): T_=S[g['bi'][:,c]]; w=g['bw'][:,c:c+1]; P+=w*np.einsum('ni,nij->nj',V,T_)[:,:3]; Q+=w*np.einsum('ni,nij->nj',g['N'],T_[:,:3,:3])
    return P,Q
