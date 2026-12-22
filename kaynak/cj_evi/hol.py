"""where can a person stand in the rooms, once by what is seen and once by what is solid"""
import numpy as np,colr,os,sys,struct; from sahne import *; from PIL import Image,ImageDraw
D=os.environ.get('EV','D:/SteamLibrary/steamapps/common/Grand Theft Auto San Andreas/modloader/Topal CJ Evi')+'/stream/'
import pickle
if os.path.exists('hepsicol.pkl'): A=pickle.load(open('hepsicol.pkl','rb'))
else:
    A={}; want={IDE[a[2]][0].lower() for a in YER if (a[3]&255)in(3,13) and np.hypot(a[4][0]-2495,a[4][1]+1702)<16 and 1008<a[4][2]<1030}
    import glob
    for b in [rd(f) for f in names('.col')]+[open(f,'rb').read() for f in glob.glob(G+'models/coll/*.col')]:
        try: R_=colr.read(b)
        except Exception: continue
        for c in R_:
            if c['name'].lower() in want: A[c['name'].lower()]=c
    pickle.dump(A,open('hepsicol.pkl','wb'))
for f in os.listdir(D):
    if f.endswith('.col'):
        for c in colr.read(open(D+f,'rb').read()): A[c['name'].lower()]=c
LI=[a for a in YER if (a[3]&255)in(3,13) and np.hypot(a[4][0]-2495,a[4][1]+1702)<16 and 1008<a[4][2]<1030]
def ctri(c,P,R):
    T=[]; V=c['V']@R.T+P if len(c['V']) else c['V']
    for f in c['F']: T.append(V[list(f[:3])])
    for b in c['box']:
        l,h=np.array(b[:3]),np.array(b[3:6]); q=np.array([(x,y,z) for z in(l[2],h[2]) for x,y in((l[0],l[1]),(h[0],l[1]),(h[0],h[1]),(l[0],h[1]))])@R.T+P
        for a in((0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): T+=[q[[a[0],a[1],a[2]]],q[[a[0],a[2],a[3]]]]
    return np.array(T).reshape(-1,3,3)
def vtri(mid):
    n=IDE[mid][0]; p=D+n+'.dff'; p=p if os.path.exists(p) else None; b=open(p,'rb').read() if p else rd(n+'.dff'); fr,P=dff(b); out=[]
    for f,g in P: M=fr[f][1] if len(P)>1 else np.eye(4); V=(np.c_[g['V'],np.ones(len(g['V']))]@M)[:,:3]; out.append(V[g['tri']])
    return np.concatenate(out),bool(p)
COL,VIS=[],[]
for a in LI:
    n=IDE[a[2]][0].lower(); R=rot(a[5]); P=np.array(a[4]); c=A.get(n); C_=ctri(c,P,R) if c else np.zeros((0,3,3)); V_,own=vtri(a[2]); V_=V_@R.T+P; COL.append((n,C_)); VIS.append((n,V_))
if __name__=='__main__':
    for a,(n,c),(_,v) in zip(LI,COL,VIS): print(a[2],n,np.round(a[4],1).tolist(),'solid',len(c),'seen',len(v),'z %.1f..%.1f'%(c[...,2].min(),c[...,2].max()) if len(c) else '')
S=.05; X0,X1,Y0,Y1=2489.6,2502.4,-1713.4,-1690.6; W,H=int((X1-X0)/S),int((Y1-Y0)/S)
def dots(T,st=.03):
    """points all over the triangles"""
    out=[]
    for t in T:
        a,b,c=t; e=max(np.linalg.norm(b-a),np.linalg.norm(c-a),np.linalg.norm(c-b)); n=int(min(400,np.ceil(e/st)))+1; i,j=np.meshgrid(np.arange(n+1),np.arange(n+1)); k=i+j<=n; u,v=i[k]/n,j[k]/n; out.append(a+(b-a)*u[:,None]+(c-a)*v[:,None])
    return np.concatenate(out) if out else np.zeros((0,3))
def ij(p): return ((p[:,1]-Y0)/S).astype(int),((p[:,0]-X0)/S).astype(int)
def occ(p,lo,hi):
    """cells with something between two heights above the local floor map"""
    g=np.zeros((H,W),bool); q=p[(p[:,0]>X0)&(p[:,0]<X1)&(p[:,1]>Y0)&(p[:,1]<Y1)]; y,x=ij(q); k=(q[:,2]>FL[y,x]+lo)&(q[:,2]<FL[y,x]+hi); g[y[k],x[k]]=1; return g
def grow(m,r):
    o=m.copy(); n=int(np.ceil(r/S))
    for dy in range(-n,n+1):
        for dx in range(-n,n+1):
            if 0<dx*dx+dy*dy<=(r/S)**2: o|=np.roll(np.roll(m,dy,0),dx,1)
    return o
def flood(free,s,z=None):
    from collections import deque
    o=np.zeros_like(free); 
    if not free[s]: print('start not free',s); return o
    o[s]=1; Q=deque([s])
    while Q:
        y,x=Q.popleft()
        for a,b in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=a<H and 0<=b<W and free[a,b] and not o[a,b] and abs(z[a,b]-z[y,x])<.34: o[a,b]=1; Q.append((a,b))
    return o
def cell(x,y): return int((y-Y0)/S),int((x-X0)/S)
if __name__=='__main__':
    cp=np.concatenate([dots(c) for _,c in COL]); vp=np.concatenate([dots(v) for _,v in VIS]); src=np.concatenate([np.full(len(dots(c)),i) for i,(_,c) in enumerate(COL)]); n=lambda T:np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
    ct=np.concatenate([c for _,c in COL]); N_=n(ct); up=abs(N_[:,2])/np.linalg.norm(N_,axis=1).clip(1e-9)>.75; fp=dots(ct[up])
    np.savez('hol.npz',cp=cp,vp=vp,fp=fp,src=src)
    im=Image.new('RGB',(2*W*3+20,H*3),(255,255,255))
    for fl,(lo,hi) in enumerate(((1013.4,1016.0),(1016.9,1018.6))):
        q=fp[(fp[:,2]>lo)&(fp[:,2]<hi)&(fp[:,0]>X0)&(fp[:,0]<X1)&(fp[:,1]>Y0)&(fp[:,1]<Y1)]; FL=np.full((H,W),-9.); y,x=ij(q); 
        base=1013.75 if fl==0 else 1017.34; k=q[:,2]<base+.3; FL[:]=-9; np.maximum.at(FL,(y[k],x[k]),q[k,2]); floor=FL>0; FL[~floor]=base
        c0,v0=occ(cp,.42,1.75),occ(vp,.42,1.75); c,v=grow(c0,.33),grow(v0,.33); s=cell(2496.,-1698.5) if fl==0 else cell(2499.4,-1707.)
        rc=flood(floor&~c,s,FL); rv=flood(floor&~v,s,FL); inv=rv&~rc; gh=rc&~rv; print('floor',fl,'reach solid',rc.sum()*S*S,'m2; by sight',rv.sum()*S*S,'invisible wall',round(inv.sum()*S*S,2),'walks through things',round(gh.sum()*S*S,2))
        o=np.full((H,W,3),255,'u1'); o[~floor]=(210,210,210); o[rv&rc]=(180,235,180); o[inv]=(255,150,60); o[gh]=(120,160,255); o[c0]=(150,150,150); o[v0]=(0,0,0); o[c0&~grow(v0,.08)]=(255,0,0)
        J=Image.fromarray(o[::-1]).resize((W*3,H*3),0); d=ImageDraw.Draw(J)
        for g in range(2490,2503): d.text(((g-X0)/S*3,2),str(g),fill=(0,0,200))
        for g in range(-1713,-1690): d.text((0,(Y1-g)/S*3-5),str(g),fill=(0,0,200))
        im.paste(J,(fl*(W*3+20),0))
        from collections import Counter
        k=(cp[:,0]>X0)&(cp[:,0]<X1)&(cp[:,1]>Y0)&(cp[:,1]<Y1); y,x=ij(cp[k]); z=cp[k,2]; bad=(c0&~grow(v0,.08))[y,x]&(z>FL[y,x]+.42)&(z<FL[y,x]+1.75); print('   invisible solid pieces come from',{COL[i][0]:c for i,c in Counter(src[k][bad]).most_common(6)})
    im.save('hol.png')
