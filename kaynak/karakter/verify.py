import struct,sys,warnings; warnings.filterwarnings('ignore')
import numpy as np
from PIL import Image
from dfflib import walk,geos,normals,render
from txdlib import textures,decode
import export as E
from skel import hanim
from concurrent.futures import ProcessPoolExecutor
def raw(b):
    "per clump: geometry chunk bytes"
    r=[];o=0
    while o+12<=len(b):
        t,s,v=struct.unpack_from('<III',b,o)
        if t!=0x10: break
        for t2,o2,s2 in walk(b,o,o+12+s):
            if t2==0xF: r.append(b[o2-12:o2+s2])
        o+=12+s
    return r
def roundtrip(f):
    b=open(f'{E.O}/{f}.dff','rb').read(); G=geos(b)[0]; R=raw(b)
    for g,r in zip(G,R):
        for tt,oo,ss in walk(r,0,len(r)):
            if tt==0x116: nb,nu=r[oo],r[oo+1]; used=r[oo+4:oo+4+nu]; inv=np.frombuffer(r,'<f4',nb*16,oo+4+nu+g['nv']*20).reshape(nb,16)
            if tt==0x50E: bmo=(oo,ss)
        n=E.geom(g['V'],g['N'],g['uv'],g['tri'],g['bi'],g['bw'],inv)
        df=[i for i in range(min(len(n),len(r))) if n[i]!=r[i]]; tag=lambda i:next((hex(t) for t,o,s in reversed(list(walk(r,0,len(r)))) if o<=i<o+s),'?')
        from collections import Counter
        print(f,'len',len(n),len(r),'differing bytes',len(df),Counter(tag(i) for i in df).most_common(5),df[:6])
def check(f,ref):
    b=open(f'{E.OUT}/{f}.dff','rb').read(); G,names=geos(b); ha=[h[0] for h in hanim(b)]; R=raw(b)
    same=all(np.array_equal(G[0][k],G[j][k]) for j in(1,2) for k in('V','N','uv','tri','bi','bw')); inv=[]
    for r in R:
        for tt,oo,ss in walk(r,0,len(r)):
            if tt==0x116: nb,nu=r[oo],r[oo+1]; io=oo+4+nu+G[0]['nv']*20; inv.append(np.frombuffer(r,'<f4',nb*16,io)); rest=(r[:io],r[io+nb*64:])
        if r is R[0]: first=rest
        assert rest==first,'difference outside bone matrices'
    print('  bone matrix spread between copies %.5f'%max(abs(inv[0]-inv[1]).max(),abs(inv[0]-inv[2]).max())); ok=len(G)==3 and same; g=G[2]; a=[g['tri'].max()<g['nv'],g['bi'].max()<len(ha),abs(g['bw'].sum(1)-1).max()<1e-4,np.isfinite(g['V']).all(),g['uv'].min()>-3,ok,len(b)%2048==0]; print(f,'frames',len(names),[n for n in names if n.strip().lower() in('ripped','fat','normal')],a); assert all(a); return g,ha
def skin(g,ha,rot):
    """rot: bone id -> (axis,deg); children follow"""
    from skel import skel
    f='cs_head' if len(ha)>40 else 'head'; ids,_,_,J,par=skel(f); M=[]
    for i,b in enumerate(ids):
        L=J[i]@np.linalg.inv(J[par[i]]) if par[i]>=0 else J[i].copy()
        if b in rot:
            ax,dg=rot[b]; ax=np.array(ax,float); R3=J[i][:3,:3]; a=R3@ax; a/=np.linalg.norm(a); t=np.radians(dg); K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); R=np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K; X=np.eye(4); X[:3,:3]=R.T; L=X@L
        M.append(L@M[par[i]] if par[i]>=0 else L)
    S=[np.linalg.inv(J[i])@M[i] for i in range(len(ids))]; V=np.c_[g['V'],np.ones(g['nv'])]; N=g['N']; P=np.zeros((g['nv'],3)); Q=np.zeros((g['nv'],3))
    for c in range(4):
        T=np.array(S)[g['bi'][:,c]]; w=g['bw'][:,c:c+1]; P+=w*np.einsum('ni,nij->nj',V,T)[:,:3]; Q+=w*np.einsum('ni,nij->nj',N,T[:,:3,:3])
    return P,Q
def tx(f): b=open(f'{E.OUT}/{f}.txd','rb').read(); t=next(textures(b)); return np.array(decode(b,t))
def parts(rot={},cs=False):
    o=[]
    for s,(m,t) in E.NAMES.items():
        if cs and s!='head': continue
        g,ha=GG[E.CSHEAD if cs else m]; P,N=skin(g,ha,rot); T=g['tri']; 
        fn=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); keep=(fn*N[T].sum(1)).sum(1)>0 if s=='hair' else np.ones(len(T),bool); o.append((P[:,[1,0,2]],N[:,[1,0,2]],g['uv']%1.0 if 0 else g['uv'],T,tx(t)))
    return o
def R(a): return render(*a)
def load(): return {m:check(m,s) for s,(m,_) in E.NAMES.items()}|{E.CSHEAD:check(E.CSHEAD,'cs')}
if __name__=='__main__':
    GG=load()
    [roundtrip(f) for f in('head','tshirt','cs_head')]
    z={}; wave={32:((1,0,0),95),33:((0,0,1),60),22:((0,1,0),-50),23:((0,1,0),-70),41:((0,1,0),-45),42:((0,1,0),60),5:((0,0,1),30)}; jaw={8:((0,1,0),14)}; csj={5015:((0,1,0),12),5019:((0,0,1),22),5018:((0,0,1),22),5002:((0,1,0),-10),5003:((0,1,0),-10)}
    bc=np.array((0,.02,-.12)); hc=np.array((0,.05,.63)); p0=parts(); pw=parts(wave); pj=parts(jaw); pc=parts(csj,True); pc0=parts({},True)
    jobs=[(p0,y,(400,800),bc,400) for y in(0,35,90,180)]+[(pw,y,(560,800),bc,380) for y in(0,50,180)]+[(p0,0,(560,560),hc,1400),(p0,40,(560,560),hc,1400),(pj,0,(560,560),hc,1400),(pc0,0,(560,560),hc,1400),(pc,0,(560,560),hc,1400),(pc,40,(560,560),hc,1400)]
    with ProcessPoolExecutor(6) as ex: im=list(ex.map(R,jobs))
    a=Image.new('RGB',(3280,800)); x=0
    for i in im[:7]: a.paste(i,(x,0)); x+=i.width
    a.save('out/v_body.png'); a=Image.new('RGB',(1680,1120)); [a.paste(i,((k%3)*560,(k//3)*560)) for k,i in enumerate(im[7:])]; a.save('out/v_head.png')
