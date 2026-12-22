import numpy as np,pickle,sys; import carp
B=np.array([2488.,-1669.,12.4]); D=pickle.load(open('../evy/mah.pkl','rb')); T,_=(lambda r:(r if isinstance(r,tuple) else (r,None)))(carp.around(2488,-1669,13,45))
T=np.asarray(T); 
if T.ndim!=3: T=np.asarray(T[0])
print('world triangles',T.shape)
def ground(x,y,z0=16.5):
    a,b,c=T[:,0],T[:,1],T[:,2]; d=(b[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,1]-c[:,1]); ok=np.abs(d)>1e-9; u=((b[:,1]-c[:,1])*(x-c[:,0])+(c[:,0]-b[:,0])*(y-c[:,1]))/np.where(ok,d,1); v=((c[:,1]-a[:,1])*(x-c[:,0])+(a[:,0]-c[:,0])*(y-c[:,1]))/np.where(ok,d,1); w=1-u-v; k=ok&(u>=0)&(v>=0)&(w>=0); z=u*a[:,2]+v*b[:,2]+w*c[:,2]; z=z[k&(z<z0)]; return z.max() if len(z) else np.nan
def near(x,y,zg,lo=.35,hi=1.8):
    """distance to the nearest wall at body height"""
    m=9.; Q=T[(T[:,:,0].min(1)<x+3)&(T[:,:,0].max(1)>x-3)&(T[:,:,1].min(1)<y+3)&(T[:,:,1].max(1)>y-3)&(T[:,:,2].max(1)>zg+lo)&(T[:,:,2].min(1)<zg+hi)]
    for t in Q:
        s=np.linspace(0,1,13); u,v=np.meshgrid(s,s); k=u+v<=1; p=t[0]+(t[1]-t[0])*u[k][:,None]+(t[2]-t[0])*v[k][:,None]; q=p[(p[:,2]>zg+lo)&(p[:,2]<zg+hi)]
        if len(q): m=min(m,np.hypot(q[:,0]-x,q[:,1]-y).min())
    for part,L in D['cols'].items():
        for lo_,hi_,_s in L:
            if hi_[2]<zg+lo or lo_[2]>zg+hi: continue
            dx=max(lo_[0]-x,0,x-hi_[0]); dy=max(lo_[1]-y,0,y-hi_[1]); m=min(m,np.hypot(dx,dy))
    return m
if __name__=='__main__':
    P=eval(open('kisi.txt',encoding='utf8').read())
    for n,(x,y) in P.items(): z=ground(x,y); print(f'{n:14s} {x:8.1f} {y:8.1f} ground {z:6.2f} room {near(x,y,z):.2f}')
    if len(sys.argv)>1:
        X=np.arange(2460,2471,.5); 
        for y in np.arange(-1667,-1683,-.75): print(f'{y:8.2f} '+' '.join((lambda z:'  .' if z!=z else f'{min(near(x,y,z),9.9):3.1f}')(ground(x,y)) for x in X))
        print('         '+' '.join(f'{x%100:3.0f}' for x in X))
