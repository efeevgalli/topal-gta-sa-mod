"""per-texel maps of a character picture: 3D place, normal, body part, cloth piece number"""
import sys,os,struct,pickle,numpy as np,cv2; sys.path[:0]=['..','../city']
from dump import R,tc,rd; from dfflib import geos,normals,walk
M=pickle.load(open('m.pkl','rb')); 
PART={1:'pelvis',2:'spine',3:'chest',4:'neck',5:'head',6:'head',7:'head',8:'head',201:'belly',301:'chest',302:'chest'}
for s,b in(('R',20),('L',30)):
    for i,n in enumerate(('clav','uarm','farm','hand','hand','hand')): PART[b+1+i]=s+n
for s,b in(('L',40),('R',50)):
    for i,n in enumerate(('thigh','calf','foot','foot')): PART[b+1+i]=s+n
def ids(b):
    for t,o,s in walk(b,0,len(b)):
        if t==0x11E and s>=12:
            v,i,n=struct.unpack_from('<III',b,o)
            if n: return [struct.unpack_from('<III',b,o+20+12*k)[0] for k in range(n)]
def maps(m,S=4):
    f=f'maps_{m}.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    b=rd(m+'.dff',tc); g=geos(b)[0][0]; V=g['V']; N=g['N'] if g['N'] is not None else normals(V,g['tri']); N=normals(V,g['tri']) if np.isnan(N).any() or np.median(np.linalg.norm(N,axis=1))<.5 else N; I=ids(b)
    import txdlib; T=list(txdlib.textures(rd(m+'.txd',tc))); big=max(T,key=lambda t:t['w']*t['h']); w,h=big['w']*S,big['h']*S
    dom=g['bi'][np.arange(len(V)),g['bw'].argmax(1)]; P=np.array([PART.get(I[d],'?%d'%I[d]) for d in dom])
    # model frame -> right, front, up
    head=V[P=='head'].mean(0); foot=V[np.char.endswith(P,'foot')].mean(0); up=np.argmax(np.abs(head-foot)); U=np.zeros(3); U[up]=np.sign(head[up]-foot[up])
    r=V[np.char.startswith(P,'R')&np.char.endswith(P,'farm')].mean(0)-V[np.char.startswith(P,'L')&np.char.endswith(P,'farm')].mean(0); r[up]=0; k=np.argmax(np.abs(r)); Rr=np.zeros(3); Rr[k]=np.sign(r[k]); F=np.cross(U,Rr)
    A=np.stack([Rr,F,U]); Q=V@A.T; n=N@A.T; Q[:,2]-=Q[:,2].min(); Q[:,:2]-=np.median(Q[(P=='chest')|(P=='spine')][:,:2],0)
    from view import order; main=order(m).index(big['name']); tri=g['tri'][(g['mat']==main)|(len(T)==1)]; uv=g['uv']
    # cloth pieces: triangles joined through equal uv points
    key={}; par=list(range(len(V)))
    def fd(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for i,u in enumerate(np.round(uv*[w,h]).astype(int).tolist()): key.setdefault(tuple(u),[]).append(i)
    for L in key.values():
        for a in L[1:]: par[fd(a)]=fd(L[0])
    for t in tri: par[fd(t[1])]=fd(t[0]); par[fd(t[2])]=fd(t[0])
    pos=np.zeros((h,w,3),'f4'); nr=np.zeros((h,w,3),'f4'); lab=-np.ones((h,w),int); prt=np.full((h,w),'',dtype='U8'); cov=np.zeros((h,w),'u1'); mir=np.zeros((h,w),'f4')
    for t in tri:
        u=uv[t]%1.00001; q=u*[w,h]; x0,y0=np.floor(q.min(0)-1).astype(int).clip(0); x1,y1=np.ceil(q.max(0)+2).astype(int); x1,y1=min(x1,w),min(y1,h)
        d=(q[1,0]-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(q[1,1]-q[0,1])
        if abs(d)<1e-6 or x1<=x0 or y1<=y0: continue
        X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); b1=((X-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(Y-q[0,1]))/d; b2=((q[1,0]-q[0,0])*(Y-q[0,1])-(X-q[0,0])*(q[1,1]-q[0,1]))/d; b0=1-b1-b2; k=(b0>-.02)&(b1>-.02)&(b2>-.02)
        if not k.any(): continue
        B=np.stack([b0[k],b1[k],b2[k]],1); yy,xx=np.nonzero(k); yy+=y0; xx+=x0; p=B@Q[t]; old=cov[yy,xx]>0; mir[yy[old],xx[old]]=np.maximum(mir[yy[old],xx[old]],np.linalg.norm(pos[yy[old],xx[old]]-p[old],axis=1))
        pos[yy,xx]=p; nr[yy,xx]=B@n[t]; cov[yy,xx]=1; prt[yy,xx]=P[t][np.argmax(B,1)]; l=fd(t[0]); new=~old; L0=lab[yy[old],xx[old]]
        if old.sum()>.5*len(yy):
            for z in np.unique(L0[L0>=0]):
                if fd(z)!=fd(l) and (L0==z).mean()>.5: par[fd(l)]=fd(z)
        lab[yy,xx]=l
    root=np.array([fd(i) for i in range(len(V))]); lab[lab>=0]=root[lab[lab>=0]]
    u,c=np.unique(lab[lab>=0],return_counts=True); o=u[np.argsort(-c)]; L2=-np.ones_like(lab); 
    for i,z in enumerate(o): L2[lab==z]=i
    # spread the maps a few pixels past the edges
    D,ix=cv2.distanceTransformWithLabels((cov==0).astype('u1'),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); yy,xx=np.nonzero(cov); tb=np.zeros(ix.max()+1,int); tb[ix[yy,xx]]=np.arange(len(yy)); near=D<10; s=tb[ix]; yn,xn=yy[s],xx[s]
    o=dict(A=A,w=w,h=h,name=big['name'],pos=pos[yn,xn],nr=nr[yn,xn],lab=np.where(near,L2[yn,xn],-1).astype('i2'),prt=np.where(near,prt[yn,xn],''),cov=cov>0,mir=mir[yn,xn],near=near)
    pickle.dump(o,open(f,'wb')); return o
def lblsheet(L,fn):
    from PIL import Image,ImageDraw,ImageFont; f=ImageFont.truetype('arialbd.ttf',15); o=Image.new('RGB',(len(L)*262,540),(40,40,50)); d=ImageDraw.Draw(o); 
    for i,m in enumerate(L):
        q=maps(m); im=np.array(Image.open(f"orig/{m}__{q['name']}.png").convert('RGB').resize((256,512),Image.LANCZOS)).astype('f4'); im=im*.75+50; l=cv2.resize(q['lab'].astype('f4'),(256,512),interpolation=cv2.INTER_NEAREST).astype(int); e=(l!=np.roll(l,1,0))|(l!=np.roll(l,1,1)); im[e]=(255,0,255); o.paste(Image.fromarray(im.clip(0,255).astype('u1')),(i*262,0)); d.text((i*262+4,516),m,font=f,fill='white')
        for k in range(l.max()+1):
            a=(l==k)
            if a.sum()<260: continue
            D=cv2.distanceTransform(a.astype('u1'),cv2.DIST_L2,3); y,x=np.unravel_index(D.argmax(),D.shape); d.text((i*262+x-7,y-8),str(k),font=f,fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
    o.save(fn)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    L=[m for m in R if m not in('mafboss_',)]
    with ProcessPoolExecutor(8) as ex: A=list(ex.map(maps,L))
    for m,q in zip(L,A):
        t=np.isin(q['prt'],('chest','spine','belly'))&q['cov']; print(m,q['w'],q['h'],'pieces',q['lab'].max()+1,'cov',round(q['cov'].mean(),2),'mirrored torso',round((q['mir'][t]>.04).mean(),2),'height',round(float(q['pos'][q['cov']][:,2].max()),2),sorted(set(q['prt'][q['cov']]))[:3])
    for k in range(0,len(L),9): lblsheet(L[k:k+9],f'lab{k//9}.png')
