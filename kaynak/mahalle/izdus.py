"""decals laid on the real walls: grid points with a small distance to the wall"""
from izd import *
OUT={}
def hit(o,d,skip=('plant','agave','bush','palm','tree','wire','lamp','fence','grass','plan')):
    t,n=ray(o,d,skip); return np.array(o)+np.array(d)*t if np.isfinite(t) else None
def dec(name,corner,u,v,n,W,Hh,nx,ny,dist,off):
    """corner bottom left seen from the front, u right, v up, n towards the viewer"""
    G=np.zeros((ny+1,nx+1,3)); c,u,v,n=[np.array(a,float) for a in(corner,u,v,n)]; bad=0
    for j in range(ny+1):
        for i in range(nx+1):
            p=c+u*W*i/nx+v*Hh*j/ny; h=hit(p+n*dist,-n)
            if h is None or abs((h-p)@n)>.6: bad+=1; h=p
            G[j,i]=h+n*off
    OUT[name]=G; d=(G-c)@n; print(name,'missed',bad,'of',G[...,0].size,'depth',d.min().round(3),d.max().round(3))
dec('ev',(2479.53,-1636.5,17.55),(0,-1,0),(0,0,1),(-1,0,0),6.,3.,6,4,1.2,.035)
ys=[y for y in np.arange(-1677,-1669,.05) if ray((2519,y,15.6),(1,0,0),('plant','agave','bush'))[1].startswith('ws_garagedoor2')]; zs=[q for q in np.arange(13,18,.05) if ray((2520,-1673.4,q),(1,0,0),('plant','agave','bush'))[1].startswith('ws_garagedoor2')]; print('garage door',min(ys),max(ys),min(zs),max(zs))
y0,y1,z0,z1=min(ys)+.12,max(ys)-.12,min(zs)+.10,max(zs)-.10; w=min(y1-y0,z1-z0); cy=(y0+y1)/2; dec('garaj',(2520.72,cy+w/2,z0+(z1-z0-w)/2),(0,-1,0),(0,0,1),(-1,0,0),w,w,5,5,.5,.05)
# the road: flat rings
G=[]
for r in(0,1.7,3.4,5.2): G.append([[2489.5+r*np.sin(a),-1669+r*np.cos(a),0] for a in np.linspace(0,2*np.pi,33)])
G=np.array(G)
for q in G.reshape(-1,3): t,_=ray((q[0],q[1],15.),(0,0,-1),('wire',)); q[2]=15-t+.045
OUT['yol']=G; print('road',G[...,2].min(),G[...,2].max())
# the bridge: every column finds the flat face
Y=np.linspace(-1675,-1661,15); B=[]
for y in Y:
    f=[q for q in np.arange(16,27,.05) if abs(2470-ray((2470,y,q),(-1,0,0),('plant','tree','wire','lamp','palm','shingle','leaves','bush','roof'))[0]-2442.8)<.06 and 'brij2' in ray((2470,y,q),(-1,0,0),('plant','tree','wire','lamp','palm','shingle','leaves','bush','roof'))[1]]; B.append((min(f),max(f)) if f else (np.nan,np.nan))
B=np.array(B); print('bridge',B.round(2).tolist()); m=np.polyfit(Y[np.isfinite(B[:,0])],B[np.isfinite(B[:,0])].mean(1),3); h=np.nanmin(B[:,1]-B[:,0]); print('height',h); c=np.polyval(m,Y); hh=min(h*.92,3.25)/2; OUT['kopru']=np.array([[(2442.86,y,q+s*hh) for y,q in zip(Y,c)] for s in(-1,1)]); np.savez('../evy/izdus.npz',**OUT)
