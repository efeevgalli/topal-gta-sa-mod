"""Paint hand and ear pictures in their own flat layout, from the 3D shape."""
import numpy as np,os
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__)); Z=np.load(f'{H}/bl/hand.npz'); AO=np.load(f'{H}/bl/ao.npz')['ao']
from armskin import noise
un=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def blur(a,s):
    k=max(int(np.ceil(3*s)),1); g=np.exp(-.5*(np.arange(-k,k+1)/s)**2); g/=g.sum()
    for ax in(0,1): p=np.pad(a,[(k,k) if i==ax else (0,0) for i in range(a.ndim)],'edge'); n=a.shape[ax]; a=sum(np.take(p,range(i,i+n),ax)*c for i,c in enumerate(g))
    return a
def raster(T,UVn,attr,n):
    """T: triangles (vertex ids), UVn: corner uv 0..1, attr: per-vertex columns -> picture + coverage"""
    A=np.zeros((n,n,attr.shape[1])); M=np.zeros((n,n),bool); I=np.full((n,n),-1)
    for q,(t,u) in enumerate(zip(T,UVn)):
        x,y=u[:,0]*n,u[:,1]*n; d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
        if abs(d)<1e-9: continue
        x0,x1,y0,y1=max(int(x.min())-1,0),min(int(x.max())+2,n),max(int(y.min())-1,0),min(int(y.max())+2,n); X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); b=((X-x[0])*(y[2]-y[0])-(x[2]-x[0])*(Y-y[0]))/d; c=((x[1]-x[0])*(Y-y[0])-(X-x[0])*(y[1]-y[0]))/d; a=1-b-c; m=(a>=-1e-6)&(b>=-1e-6)&(c>=-1e-6)
        if m.any(): s=A[y0:y1,x0:x1]; s[m]=a[m][:,None]*attr[t[0]]+b[m][:,None]*attr[t[1]]+c[m][:,None]*attr[t[2]]; M[y0:y1,x0:x1]|=m; I[y0:y1,x0:x1][m]=q
    return A,M,I
def fill(P,M,k=10):
    P=P.copy(); M=M.copy()
    for _ in range(k):
        S=np.zeros_like(P); c=np.zeros(M.shape)
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)): q=np.roll(M,(dy,dx),(0,1)); S+=np.roll(P,(dy,dx),(0,1))*q[...,None]; c+=q
        n=(~M)&(c>0); P[n]=S[n]/c[n][:,None]; M|=n
    return P
R0,NR,F,U,W,J,wr=Z['rest'],Z['nrest'],Z['F'],Z['U'].astype(float),Z['rigW'].astype(float),Z['J'],Z['wrist']; nm=[str(x) for x in Z['rigN']]; W=W/np.maximum(W.sum(1,keepdims=True),1e-9)
AX=un(J[2,0]-wr)
def box(T):
    u=U[T].reshape(-1,2); lo,hi=u.min(0),u.max(0); s=(hi-lo).max(); return (lo+hi)/2-s*.52,s*1.04
LH=np.flatnonzero(Z['arm']&Z['left'][F].all(1)); s_=((R0[F[LH]]-wr)@AX); ce=U[LH].mean(1); md=np.median(ce[s_.min(1)>0],0); HT=LH[(s_.min(1)>-.03)&(np.abs(ce-md)<.16).all(1)]; HBOX=box(HT)
ET=np.flatnonzero(Z['ear']&Z['left'][F].all(1)); EBOX=box(ET)
def near_line(P,Q):
    d=np.full(P.shape[:-1],9.); 
    for a,b in zip(Q[:-1],Q[1:]): ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab),0,1); d=np.minimum(d,np.linalg.norm(P-a-t[...,None]*ab,axis=-1))
    return d
def smooth(Q,n=6):
    Q=np.array(Q,float)
    for _ in range(3): Q=np.concatenate([Q[:1]]+[np.stack([.75*a+.25*b,.25*a+.75*b]) for a,b in zip(Q[:-1],Q[1:])]+[Q[-1:]])
    return Q
def hand_hair(sk,n,P,M,fw,dr,isf,nail,up,side,q=5,seed=11):
    """fine sparse hairs, grown along the 3D skin: back of the hand (denser on the little-finger side) and first finger segments"""
    r=np.random.default_rng(seed); Pf=fill(P,M,6); jx=(np.roll(Pf,-1,1)-np.roll(Pf,1,1))/2; jy=(np.roll(Pf,-1,0)-np.roll(Pf,1,0))/2; mm=np.median(np.linalg.norm(jx[M],axis=1)); s=(P-wr)@AX; L=(J[2,0]-wr)@AX; w_=J[4,0]-J[1,0]; lat=np.clip(((P-J[1,0])@w_)/(w_@w_),-.3,1.2)
    den=np.interp(s/L,[-.06,.03,.16,.30,.50,.72,.92],[.10,.28,.62,.80,.64,.34,.0])*np.interp(lat,[-.3,-.05,.25,.65,1.05,1.2],[.0,.12,.42,.9,1.,.55])*.55*(1-isf)*np.clip((dr-.55)/.35,0,1); flow=np.zeros((n,n,3))+un(AX*.80-side*.60)
    for f,(amp,amp2) in enumerate(((.10,0),(.42,.07),(.62,.14),(.68,.16),(.50,.08))):
        on=fw[...,f]>.6
        if f==0: continue
        a=un(J[f][1]-J[f][0]); l=np.linalg.norm(J[f][1]-J[f][0]); t=((P-J[f][0])@a)/l; b=un(J[f][2]-J[f][1]); t2=((P-J[f][1])@b)/np.linalg.norm(J[f][2]-J[f][1]); g=np.interp(t,[.22,.42,.70,.86],[0,1,1,0])*amp+np.interp(t2,[.25,.45,.6,.8],[0,1,1,0])*amp2*(t>1); den=np.where(on,g*np.clip((dr-.72)/.2,0,1),den); flow=np.where(on[...,None],un(a*.88-side*.45),flow)
    den=den*M*(~nail)*np.clip(1+.45*noise(r,n,n,18,18),.15,1.7); ar=np.linalg.norm(np.cross(jx,jy),axis=2)*M; pr=(den*ar).ravel(); tot=pr.sum()*1e4; N=int(tot*30); pick=r.choice(n*n,N,p=pr/pr.sum()); fl=noise(r,n,n,9,9); pal=np.array([(44,31,23),(58,41,30),(80,57,40),(36,26,20)],float); hair=np.zeros((n*q,n*q),'f4'); col=np.zeros((n*q,n*q,3),'f4')
    for lay in range(4):
        im=Image.new('L',(n*q,n*q),0); D=ImageDraw.Draw(im)
        for i in pick[lay::4]:
            y,x=divmod(int(i),n); fin=isf[y,x]>.5; ln=r.gamma(10,.00072 if not fin else .00047); x,y=x+r.random(),y+r.random(); th=r.normal(0,.20)+.22*fl[int(y)%n,int(x)%n]; cv=r.normal(.25,.3); pk=r.uniform(50,112)*(1 if not fin else .9); m=8; pts=[(x,y)]
            for k in range(m):
                iy,ix=min(max(int(y),0),n-1),min(max(int(x),0),n-1)
                if not M[iy,ix]: break
                A=np.stack([jx[iy,ix],jy[iy,ix]],1); v=flow[iy,ix]; nr=np.cross(A[:,0],A[:,1]); nr=nr/(np.linalg.norm(nr)+1e-12); v=v-nr*(v@nr); v=v/(np.linalg.norm(v)+1e-9); c=th+cv*(k/m-.3); v=v*np.cos(c)+np.cross(nr,v)*np.sin(c); d2=np.linalg.lstsq(A,v*ln/m,rcond=None)[0]; d2*=min(1,2./(np.hypot(*d2)+1e-9)); x+=d2[0]; y+=d2[1]; pts.append((x,y))
            for k in range(len(pts)-1): D.line([tuple(c*q for c in pts[k]),tuple(c*q for c in pts[k+1])],fill=int(pk*(1-(k/m)**2*.85)),width=3 if k<3 else 2)
        a=np.array(im,'f4')/255; c=pal[lay]; col=col*(1-a[...,None])+c*a[...,None]; hair=1-(1-hair)*(1-a)
    box=lambda a:a.reshape(n,q,n,q,-1).mean((1,3)); A=box(hair); C=box(col); sh=blur(np.roll(A,(1,1),(0,1))[...,0],.7)[...,None]; soft=blur(A[...,0],4)[...,None]; print('hand hairs',N,'mm/px %.2f'%(mm*1e3),'max cover %.2f'%A.max()); return sk*(1-.16*sh-.10*soft)*(1-A)+C
def hand(n,base):
    fw=np.stack([W[:,[i for i,x in enumerate(nm) if x.startswith(f) and x.endswith('_l')]].sum(1) for f in('thumb','index','middle','ring','pinky')],1)
    uv=(U[HT]-HBOX[0])/HBOX[1]; uv[...,1]=1-uv[...,1]; A,M,I=raster(F[HT],uv,np.hstack([R0,NR,AO[:,None],fw]),n); P,N,ao,fw=A[...,:3],un(A[...,3:6]),A[...,6],A[...,7:]; r=np.random.default_rng(3)
    sk=np.ones((n,n,3))*base; nail=np.zeros((n,n),bool); nail[M]=Z['nail'][HT][I[M]]
    nn=lambda f:un(NR[np.unique(F[HT][Z['nail'][HT]])][[k for k,v in enumerate(np.unique(F[HT][Z['nail'][HT]])) if W[v,[i for i,x in enumerate(nm) if x.startswith(f) and x.endswith('_l')]].sum()>.5]].mean(0)); D=[nn(f) for f in('thumb','index','middle','ring','pinky')]
    up=un(np.mean(D[1:],0)); up=un(up-AX*(up@AX)); side=un(J[1,0]-J[4,0]); side=un(side-AX*(side@AX)); up=un(np.cross(AX,side))*np.sign(np.cross(AX,side)@up)
    e=np.clip(((P-wr)@AX+.004)/.022,0,1); e=e*e*(3-2*e); dor=N@up; fd=sum(fw[...,k]*(N@D[k]) for k in range(5)); isf=np.clip(fw.sum(-1),0,1); dr=np.clip((np.where(isf>.5,fd,dor)+.15)/.5,0,1); pal=1-dr
    tint=lambda m,c:sk.__iadd__((m*e)[...,None]*np.array(c,float)); ns=lambda c:noise(r,n,n,c,c)
    tint(pal,(6,1,1)); tint(dr,(-5,-5,-4)); tint(ns(7),(2.5,-.5,-1)); tint(ns(26),(1.8,.8,.6)); tint(ns(100),(1.7,1.6,1.5)); tint(ns(n//2),(1.8,1.8,1.8))
    wob=ns(34)*.0006
    for f in range(5):
        ch=J[f]; wt=np.clip((fw[...,f]-.35)/.3,0,1)
        for k in(1,2):
            a=un(ch[k+1]-ch[k-1]); t=(P-ch[k])@a; on=wt*(np.linalg.norm(P-ch[k],axis=-1)<.020)
            g=on*dr*np.exp(-(t/.0058)**2); tint(g,(-2,-9,-8)); tint(g*np.sin((t+wob*1.4)*2*np.pi/.0024),(-7,-8,-8)); tint(on*dr*np.exp(-(t/.0026)**2),(-6,-8,-8))
            for o,am in((0,1),(.0022 if k==1 else 9,.55)): tint(on*pal*np.exp(-((t-o+wob)/.00062)**2)*am,(-24,-29,-27))
            tint(on*pal*np.exp(-(t/.004)**2),(5,-6,-5))
        tp=wt*np.clip(((P-ch[2])@un(ch[3]-ch[2])-.004)/.012,0,1); tint(tp*pal,(8,-6,-4)); tint(tp*dr,(4,-4,-3))
        if f:                                            # crease at the finger root, knuckle, tendon
            a=un(ch[1]-ch[0]); t=(P-ch[0])@a; lat=np.linalg.norm(P-ch[0]-t[...,None]*a,axis=-1); tint(wt*pal*np.exp(-((t-.0205+wob)/.0007)**2),(-22,-27,-25)); kn=np.exp(-(t/.008)**2-(lat/.0135)**2)*dr; tint(kn,(5,-7,-6)); tint(kn*np.sin((t+2*wob)*2*np.pi/.0031),(-2.5,-3,-3))
            q=near_line(P,np.stack([wr+up*.012+(ch[0]-wr)*.15,ch[0]+up*.010])); tint(np.exp(-(q/.0065)**2)*0+np.exp(-((np.abs((P-wr)@un(np.cross(up,ch[0]-wr))))/.0020)**2)*dr*(1-isf)*np.clip(((P-wr)@AX-.02)/.02,0,1),(6,5,4))
    for q in([(.15,.10),(.35,.45),(.28,.80),(.20,1.0)],[(.75,.12),(.62,.45),(.68,.78),(.72,1.0)],[(.62,.48),(.45,.62),(.47,.9)]):                 # veins on the back
        o=J[1,0]; w_=J[4,0]-J[1,0]; L=(J[2,0]-wr)@AX; C=smooth(q); p2=np.stack([((P-o)@(w_/np.linalg.norm(w_)))/np.linalg.norm(w_),((P-wr)@AX)/L],-1); d=near_line(p2*[np.linalg.norm(w_),L],C*[np.linalg.norm(w_),L]); v=dr*(1-isf); tint(v*np.exp(-(d/.0019)**2),(-11,-3,1)); tint(v*np.exp(-((d-.0030)/.0014)**2),(4,3,3))
    for q in([(-.22,.80),(.22,.66),(.44,.38),(.40,.06)],[(-.20,.78),(.30,.66),(.60,.56),(.88,.40)],[(1.12,.70),(.75,.74),(.45,.84),(.22,1.02)]):     # palm lines
        o=J[1,0]; w_=J[4,0]-J[1,0]; lw=np.linalg.norm(w_); L=(J[2,0]-wr)@AX; C=smooth(q)*[lw,L]; p2=np.stack([(P-o)@(w_/lw),(P-wr)@AX],-1); d=near_line(p2+wob[...,None],C); v=np.clip((-dor-.1)/.4,0,1); tint(v*np.exp(-(d/.00095)**2),(-22,-28,-26)); tint(v*np.exp(-(d/.004)**2),(3,-5,-4))
    sh=np.clip((ao-.35)/.62,0,1); sh=.50+.50*sh**.8; col=np.array([1.,.93,.90]); k=(1-sh)*e; sk=sk*(1-k[...,None]*(2-col)*.95)
    # nails
    for f in range(5):
        m=nail&(fw[...,f]>.5)
        if not m.any(): continue
        a=un(J[f][3]-J[f][2]); t=(P@a); lo,hi=np.percentile(t[m],[2,99]); q=np.clip((t-lo)/(hi-lo),0,1); c=base*np.array([1.10,1.02,1.04])[None,None]+np.array([9,9,9])*np.sin(np.pi*q)[...,None]; c=np.where((q>.86)[...,None],np.array([226,214,200.]),c); lu=np.clip((.20-q)/.10,0,1)[...,None]; c=c*(1-.45*lu)+np.array([226,196,184.])*.45*lu; sm=blur(m.astype(float),.9)[...,None]; inn=np.clip((sm-.55)/.4,0,1); ring=np.clip(1-np.abs(sm-.5)/.42,0,1); sk=sk*(1-inn)+c*inn; sk=sk*(1-.30*ring*np.where(q>.8,.5,1)[...,None])
    sk=hand_hair(sk,n,P,M,fw,dr,isf,nail,up,side)
    return fill(sk,M,14).clip(0,255)
def ear(n,base):
    uv=(U[ET]-EBOX[0])/EBOX[1]; uv[...,1]=1-uv[...,1]; A,M,I=raster(F[ET],uv,np.hstack([Z['X'],AO[:,None]]),n); ao=A[...,3]; r=np.random.default_rng(5); sk=np.ones((n,n,3))*base
    ed=M.astype(float); k=n//14; b=ed.copy()
    for _ in range(k): b=np.minimum.reduce([b]+[np.roll(b,s,a) for a in(0,1) for s in(1,-1)])*1.0
    e=np.clip((blur(b,k/2)-.05)/.6,0,1); s=np.clip((ao-.15)/.80,0,1); dark=(1-s)**1.15*(.35+.65*e); sk=sk*(1-dark[...,None]*np.array([.62,.78,.80])); hi=np.clip((ao-.93)/.07,0,1)*e; sk+=hi[...,None]*np.array([13,3,2])+(noise(r,n,n,30,30)*1.8*e)[...,None]+e[...,None]*np.array([5,-4,-4]); return fill(sk,M,10).clip(0,255)
if __name__=='__main__':
    h=hand(440,np.array([186,142,115.])); e=ear(200,np.array([186,142,115.])); o=Image.new('RGB',(1320,880)); o.paste(Image.fromarray(h.astype('u1')).resize((880,880),2),(0,0)); o.paste(Image.fromarray(e.astype('u1')).resize((440,440),2),(880,0)); o.save(f'{H}/out/skintex.png')
