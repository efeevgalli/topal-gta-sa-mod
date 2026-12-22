"""Five more outfits for Topal: new clothes around the same body, painted in 3D. -> kiy/<file>.dff/.txd and kiy/set.npz
   axes: x to the front, y to Topal's left, z up; metres"""
import warnings; warnings.filterwarnings('ignore')
import sys,os,io,contextlib,numpy as np
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/city',H+'/ui']
with contextlib.redirect_stdout(io.StringIO()):
    from kit import tmask
    import dress as Q, export as E, skintex as ST
from dress import clip,border,tau,out_n,gs,split_uv,folds,edges
K=np.load(f'{H}/bl/kbase.npz'); X,W,F0=K['X'],K['W'],K['F']; ids=[int(i) for i in K['ids']]; J={int(k):v for k,v in zip(K['kj'],K['J'])}; TI,BO=K['tights'],K['body']; CV=K['curve']
Q.NK.update(dict(zip(('xb','xf','zb','zf'),K['nk'])),curve=CV); OUT=f'{H}/kiy'; os.makedirs(OUT,exist_ok=True)
un=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9); sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
UL=np.linalg.norm(J[33]-J[32]); FL=np.linalg.norm(J[34]-J[33])
# ------------------------------------------------------------------------------------------------ shapes
def armc(P):
    """t: 0 shoulder, 1 elbow, 2 wrist; axis point; angle round the arm (0 = outer side, + = front)"""
    t=np.zeros(len(P)); ax=np.zeros((len(P),3)); ph=np.zeros(len(P))
    for s,k in((1,30),(-1,20)):
        m=P[:,1]*s>0; a,b,c=J[k+2],J[k+3],J[k+4]; u,v=un(b-a),un(c-b); p=P[m]; low=(p-b)@un(u+v)>0; t1=(p-a)@u/UL; t2=(p-b)@v/FL; t[m]=np.where(low,1+np.maximum(t2,0),np.minimum(t1,1)); q=np.where(low[:,None],b+np.outer(np.maximum((p-b)@v,0),v),a+np.outer(np.clip((p-a)@u,-.05,UL),u)); ax[m]=q; r=p-q; d=np.where(low[:,None],v,u); o=np.array([0,s,0.])-d*(d[:,1:2]*s); o=un(o); f=np.array([1.,0,0])-d*d[:,:1]; f=f-o*(f*o).sum(1,keepdims=True); f=un(f); ph[m]=np.arctan2((r*f).sum(1),(r*o).sum(1))
    return t,ax,ph
AI=[ids.index(k) for k in(32,22,33,23,34,24)]
def top(tl=.66,hb=-.140,ease=(.021,.018,.013,.010,.008),arm=((0,.3,tl_:=.66),(.010,.015,.020)),hang=.9965,wave=1.,bump=0.):
    """shirt / jacket body: tl = how far down the arm, hb = lower edge, ease = distance from the body from hem to shoulder"""
    F=F0[TI[F0].all(1)]; A=np.hstack([X,W]); hem=-.085; aw=lambda A:A[:,[3+i for i in AI]].sum(1)
    A,F=clip(A,F,lambda A:A[:,2]-hem+9*(aw(A)>.5)); A,F=clip(A,F,lambda A:np.where(aw(A)>.35,tl-armc(A[:,:3])[0],1.)); A,F=clip(A,F,lambda A:Q.neck(A[:,:3]))
    V,WW=A[:,:3],A[:,3:]; V=tau(V,F,12 if tl<1 else 6); a=aw(A); N=out_n(V,F); t,axp,ph=armc(V); c=np.array([.012,0])
    V[:,2]=np.where((V[:,2]<.06)&(a<.3),.06+(V[:,2]-.06)*((.06-hb)/(.06-hem)),V[:,2]); TV=X[TI&(W[:,[ids.index(k) for k in(32,33,34,22,23,24)]].sum(1)<.3)]; ta=np.arctan2(TV[:,1],TV[:,0]-c[0]); tR=np.hypot(TV[:,0]-c[0],TV[:,1]); th=np.arctan2(V[:,1],V[:,0]-c[0]); R=np.hypot(V[:,0]-c[0],V[:,1]); na,nz=72,64; zg=np.linspace(hb-.01,.46,nz); ag=(np.arange(na)+.5)/na*2*np.pi-np.pi; T=np.zeros((nz,na))
    for i,z in enumerate(zg):
        m=np.abs(TV[:,2]-z)<.025; dd=np.abs((ag[:,None]-ta[m][None]+np.pi)%(2*np.pi)-np.pi); w=np.exp(-(dd/.12)**2)*np.exp(-((TV[m,2]-z)/.011)**2)[None]*np.exp(np.clip((tR[m]-.2)/.012,-30,8))[None]+1e-30; T[i]=(w*tR[m][None]).sum(1)/w.sum(1)
    H_=T.copy()
    for i in range(nz-2,-1,-1):
        if zg[i]<.34: H_[i]=np.maximum(H_[i],H_[i+1]*hang)
    es=np.interp(zg,[hb,.05,.25,.40,.46],ease)[:,None]; H_=gs(gs(H_+es,2.2,1,True),2,0,False); H_=np.maximum(H_,T+min(.008,min(ease)))
    fi=np.clip((V[:,2]-zg[0])/(zg[-1]-zg[0])*(nz-1),0,nz-1.001); i0=fi.astype(int); g=fi-i0; fj=((th+np.pi)/(2*np.pi)*na-.5)%na; j0=fj.astype(int)%na; h=fj-np.floor(fj); j1=(j0+1)%na; Rt=(H_[i0,j0]*(1-h)+H_[i0,j1]*h)*(1-g)+(H_[i0+1,j0]*(1-h)+H_[i0+1,j1]*h)*g
    low=np.clip((.02-V[:,2])/.14,0,1); Rt=Rt+wave*low*(.0045*np.sin(th*7+1)+.003*np.sin(th*12+V[:,2]*30)); P=np.column_stack([c[0]+np.cos(th)*Rt,np.sin(th)*Rt,V[:,2]]); S=V+N*max(min(ease),.004)
    r=V-axp; rn=np.linalg.norm(r,axis=1,keepdims=True); e=np.interp(t,*arm)+.003*wave*np.sin(ph*4+t*9)*np.clip(t*2,0,1)+bump*np.exp(-((t-1)/.35)**2)*np.sin(t*26+2*np.sin(ph))+bump*.8*np.exp(-((t-1.75)/.2)**2)*np.sin(t*44+ph); sl=V+r/np.maximum(rn,1e-6)*e[:,None]
    wt=np.clip((.30-a)/.22,0,1)*np.clip((.455-V[:,2])/.07,0,1); wa=np.clip((a-.55)/.35,0,1)*np.clip((t-.05)/.2,0,1); Y=S*(1-wt-wa)[:,None]+P*wt[:,None]+sl*wa[:,None]; Y=tau(Y,F,4)
    b=border(F); b=b[(Y[b,2]>.38)&(np.abs(Y[b,1])<.13)]; c0=CV.mean(0); an=np.arctan2(Y[b,1]-c0[1],Y[b,0]-c0[0]); g_=np.linspace(-np.pi,np.pi,len(CV),endpoint=False); mv=np.stack([np.interp(an,g_,CV[:,i],period=2*np.pi) for i in range(3)],1)-Y[b]; dd=np.linalg.norm(Y[:,None]-Y[b][None],axis=2); j=dd.argmin(1); Y=Y+mv[j]*np.exp(-(dd.min(1)/.03)**2)[:,None]
    return dict(V=Y,W=WW,F=F,a=a,t=t)
def lip(m,k,d,sel):
    """turn an open edge inwards so the cloth has a thickness: k = share of the way to the middle, d = shift"""
    V,F=m['V'],m['F']; q=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); s=np.sort(q,1); u,iv,ct=np.unique(s,axis=0,return_inverse=True,return_counts=True); E_=q[ct[iv.ravel()]==1]; E_=E_[sel(V[E_].mean(1))]; b=np.unique(E_); par=np.arange(len(V));
    def f(i):
        while par[i]!=i: i=par[i]
        return i
    for x,y in E_: par[f(x)]=f(y)
    n=len(V); mp={}; add=[]
    for g in {f(i) for i in b}:
        L=[i for i in b if f(i)==g]; c=V[L].mean(0)
        for i in L: mp[i]=n+len(add); add.append(V[i]*(1-k)+c*k+d)
    m['V']=np.vstack([V,add]); src=list(mp); [m.__setitem__(x,np.concatenate([m[x],m[x][src]])) for x in('W','a','t','an') if x in m]; m['F']=np.vstack([F,[(y,x,mp[x]) for x,y in E_],[(y,mp[x],mp[y]) for x,y in E_]]); return m
def legs(slim=0.,zc=-.900,flare=0.,boot=None,zt=-.055):
    """trousers: slim 0 loose .. 1 tight; zc = cut height in the body's own measure; flare widens the lower edge (shorts)"""
    F=F0[TI[F0].all(1)]; A=np.hstack([X,W]); arm=[3+ids.index(k) for k in(32,33,34,22,23,24)]; A,F=clip(A,F,lambda A:zt-A[:,2]); A,F=clip(A,F,lambda A:.2-A[:,arm].sum(1)); A,F=clip(A,F,lambda A:A[:,2]-zc)
    V,WW=A[:,:3].copy(),A[:,3:].copy(); V=tau(V,F,8); z=V[:,2]; sd=np.where(V[:,1]>=0,1,-1); zz=[-.934,-.453,0,.1]; ay=np.interp(z,zz,[.170,.140,.112,.112]); ax=np.interp(z,zz,[-.004,.020,.012,.012]); dx=V[:,0]-ax; dy=V[:,1]*sd-ay; r=np.hypot(dx,dy); an=np.arctan2(dx,dy); inner=np.clip((np.abs(an)-1.9)/.8,0,1); up=np.clip((z+.16)/.10,0,1)
    Rm=np.interp(z,[-.925,-.75,-.60,-.45,-.30,-.18,-.10],[.074,.073,.075,.079,.078,.04,0])*(1-slim); e=(.010*(1-up*inner)*(1-slim*.75)+.004); R=np.maximum(r+e,Rm+.3*np.maximum(r-Rm,0)); R=np.maximum(R,r+.005)
    if slim<.5:
        R=np.maximum(R,.074+.016*np.clip((-.72-z)/.12,0,1)*np.clip(-np.sin(an),0,1)**2*(z<-.6)); kb=np.clip((-.74-z)/.08,0,1); R=R*(1-kb)+kb*(.074+.016*np.clip(-np.sin(an),0,1)**2); lo=np.clip((-.70-z)/.2,0,1); R=R+lo*np.clip((z+.899)/.05,0,1)*(.0045*np.sin(z*95+an*1.5)+.003*np.sin(an*3+z*60))+np.exp(-((z+.45)/.06)**2)*.003*np.sin(z*130+an)
    if flare: R=R+flare*sm(-z,.16,-zc)*(1-.55*inner)+.004*sm(-z,.2,-zc)*np.sin(an*5+z*20)
    if boot: R=np.where(z<boot,np.maximum(R,r+.016)+.002*np.sin(z*120),R)
    nx=ax+np.sin(an)*R; ny=ay+np.cos(an)*R; ny=np.where(np.abs(V[:,1])<.004,0,np.maximum(ny,.0015)); Y=np.column_stack([nx,ny*sd,z]); N=out_n(V,F); hip=np.clip((z+.12)/.08,0,1)[:,None]; Y=Y*(1-hip)+(V+N*(.011-.006*slim))*hip; Y[:,2]=np.where(z<-.5,-.5+(z+.5)*(.512/.400),z) if zc<-.8 else z; Y=tau(Y,F,3); return dict(V=Y,W=WW,F=F,an=an)
def shins(sock=-.60,over=.0055):
    """bare legs with socks, from the body itself"""
    F=K['LF']; A=np.hstack([X,W]); A,F=clip(A,F,lambda A:-.33-A[:,2]); A,F=clip(A,F,lambda A:A[:,2]+1.0); V,WW=A[:,:3].copy(),A[:,3:]; N=out_n(V,F);
    for s in(1,-1):          # normals must look away from each leg, not from the middle
        m=V[:,1]*s>0; c=np.array([.01,s*.155,0]);
        if ((V[m]-c)[:,:2]*N[m][:,:2]).sum()<0: N[m]*=-1
    V=V+N*over*sm(-V[:,2],-sock-.004,-sock+.004)[:,None]; return dict(V=V,W=WW,F=F,N=N)
def near(P,PX,PW,k=4):
    D=((P[:,None]-PX[None])**2).sum(2); j=np.argpartition(D,k,1)[:,:k]; w=1/(np.take_along_axis(D,j,1)+1e-7); w/=w.sum(1,keepdims=True); return (PW[j]*w[...,None]).sum(1)
def tube(prof,loop,rect,side=0):
    """surface through rings: prof(k, points, angle) -> ring; loop = number of rings"""
def ringmesh(L,closed=True,flip=False):
    """L: rings (m,n,3) -> V, F, uv(0..1: along the ring, across)"""
    L=np.asarray(L); m,n=L.shape[:2]; c=n+(1 if closed else 0); G=np.concatenate([L,L[:,:1]],1) if closed else L; V=G.reshape(-1,3); uv=np.stack(np.meshgrid(np.linspace(0,1,c),np.linspace(0,1,m)),-1).reshape(-1,2); F=[]
    for j in range(m-1):
        for i in range(c-1): p=j*c+i; F+=[(p,p+1,p+c+1),(p,p+c+1,p+c)]
    F=np.array(F); F=F[:,::-1] if flip else F; k=np.round(V,5); _,iv=np.unique(k,axis=0,return_inverse=True); iv=iv.ravel(); N=np.zeros((iv.max()+1,3)); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); [np.add.at(N,iv[F[:,q]],fn) for q in range(3)]; return dict(V=V,F=F,N=un(N[iv]),uv=uv)
C0=CV.mean(0); CD=CV-C0; CD=un(CD*[1,1,0]); CA=np.arctan2(CV[:,1]-C0[1],CV[:,0]-C0[0]); BK=np.clip(-np.cos(CA),0,1)          # neck line: outward direction, angle (0 = front), how far back
upv=np.array([0,0,1.])
def collar(pr,sel=None):
    """pr: [(outwards,up)...] or a function of (angle, back share) giving the list"""
    if callable(pr): R=np.stack([pr(a,b) for a,b in zip(CA,BK)],1)
    else: R=np.repeat(np.array(pr,float)[:,None],len(CV),1)
    L=CV[None]+CD[None]*R[...,:1]+upv*R[...,1:2]
    if sel is None: m=ringmesh(L)
    else: o=np.argsort((CA+2*np.pi)%(2*np.pi)); o=o[sel((CA[o]+2*np.pi)%(2*np.pi))]; m=ringmesh(L[:,o],False)
    c=C0+upv*.01; q=(m['N']*(m['V']-c)).sum(1).mean(); return m
def orient(m,out):
    """make the faces look along the given directions"""
    F=m['F']; fn=np.cross(m['V'][F[:,1]]-m['V'][F[:,0]],m['V'][F[:,2]]-m['V'][F[:,0]]);
    if (fn*out[F].mean(1)).sum()<0: m['F']=F[:,::-1]
    if (m['N']*out).sum()<0: m['N']=-m['N']
    return m
# ------------------------------------------------------------------------------------------------ pictures
def text(s,f,w,h,c): m=tmask(s,f); k=min(w/m.width,h/m.height); m=m.resize((max(1,int(m.width*k)),max(1,int(m.height*k))),Image.LANCZOS); return m
class Atlas:
    def __init__(s,w,h,bg): s.w,s.h=w,h; s.a=np.zeros((h,w,3)); s.a[:]=bg; s.m=np.zeros((h,w),bool)
    def maps(s,F,uvf,attr):
        """per texel values of the corner data"""
        n=max(s.w,s.h); A,M,_=ST.raster(F,uvf*[s.w/n,s.h/n],attr,n); return A[:s.h,:s.w],M[:s.h,:s.w]
    def put(s,M,C): s.a[M]=C[M]; s.m|=M
    def swatch(s,x,y,im):
        im=np.asarray(im.convert('RGB') if isinstance(im,Image.Image) else im,float); h,w=im.shape[:2]; p=np.pad(im,((3,3),(3,3),(0,0)),'edge'); yy,xx=np.arange(y-3,y+h+3),np.arange(x-3,x+w+3); iy=(yy>=0)&(yy<s.h); ix=(xx>=0)&(xx<s.w); s.a[np.ix_(yy[iy],xx[ix])]=p[np.ix_(iy,ix)]; s.m[np.ix_(yy[iy],xx[ix])]=True; return lambda uv:np.column_stack([(x+.5+uv[:,0]*(w-1))/s.w,(y+.5+uv[:,1]*(h-1))/s.h])
    def done(s):
        a=ST.fill(s.a,s.m,14).clip(0,255); return Image.fromarray(np.dstack([a,np.full(s.m.shape,255)]).astype('u1'),'RGBA')
def flatim(c,w=20,h=20,seed=0,am=.04): r=np.random.default_rng(seed); return np.array(c,float)[None,None]*(1+r.normal(0,am,(h,w,1)))
FO={}
def fold(seed,n=36,ln=260,am=.42,vert=False):
    k=(seed,n,ln,am,vert)
    if k not in FO: FO[k]=folds(512,512,seed,n,ln*.5,am,vert)*1.0
    return FO[k]
def samp(im,u,v,wrap=False):
    h,w=im.shape[:2]; x=u*(w-1); y=v*(h-1); x0=np.floor(x).astype(int); y0=np.floor(y).astype(int); fx,fy=x-x0,y-y0; g=(lambda i,n:i%n) if wrap else (lambda i,n:np.clip(i,0,n-1));
    if im.ndim==3: fx,fy=fx[...,None],fy[...,None]
    return (im[g(y0,h),g(x0,w)]*(1-fx)+im[g(y0,h),g(x0+1,w)]*fx)*(1-fy)+(im[g(y0+1,h),g(x0,w)]*(1-fx)+im[g(y0+1,h),g(x0+1,w)]*fx)*fy
def decal(C,G,im,cy,cz,w,on,h=None):
    """lay an RGBA picture on the front (on=1) or the back (on=-1), centre and width in metres"""
    im=np.asarray(im.convert('RGBA'),float); h=h or w*im.shape[0]/im.shape[1]; u=.5+(G['y']-cy)/w*(1 if on>0 else -1); v=.5-(G['z']-cz)/h; k=(u>0)&(u<1)&(v>0)&(v<1)&(G['fr'] if on>0 else ~G['fr'])&(~G['arm']); q=samp(im,np.clip(u,0,1),np.clip(v,0,1)); al=(q[...,3]/255*k)[...,None]; return C*(1-al)+q[...,:3]*al*np.clip(G['l'][...,None],.7,1.15)
def word(s,f,c,edge=None,ew=0,grad2=None,pad=16):
    m=tmask(s,f); m=m.resize((int(m.width*220/m.height),220),Image.LANCZOS); P=ew+pad; L=Image.new('L',(m.width+2*P,m.height+2*P)); L.paste(m,(P,P)); o=Image.new('RGBA',L.size,(0,0,0,0))
    c=tuple(int(q) for q in c); edge=None if edge is None else tuple(int(q) for q in edge)
    if edge: e=L.filter(ImageFilter.MaxFilter(2*ew+1)); o.paste(Image.new('RGBA',L.size,tuple(edge)+(255,)),(0,0),e)
    if grad2: t=np.linspace(0,1,L.height)[:,None,None]; g=np.broadcast_to(np.array(c)*(1-t)+np.array(grad2)*t,(L.height,L.width,3)); col=Image.fromarray(g.astype('u1')).convert('RGBA')
    else: col=Image.new('RGBA',L.size,tuple(c)+(255,))
    o.paste(col,(0,0),L); return o
def flip_front(im): return im
TX0,TX1,TXS=.29,400,1024      # half width of the body shown in the picture
def topparts(m,paint,trim,bg):
    """clothes of the upper body: picture 1024x512, front | back | sleeves; trim = [(mesh, picture)] extra pieces"""
    V,F=m['V'],m['F']; N=out_n(V,F); arm=(m['a'][F].mean(1)>.5)&(m['t'][F].mean(1)>.10); fr=N[F].mean(1)[:,0]>0; t,_,ph=armc(V); at=Atlas(1024,512,bg); tl=max(m['t'].max(),.01); uvf=np.zeros((len(F),3,2)); yy,zz=V[F][...,1],V[F][...,2]; hb=V[~(m['a']>.3)][:,2].min();
    fc=V[F].mean(1); fr=fc[:,0]>.012; th=np.arctan2(yy,V[F][...,0]-.012); th=np.where(fr[:,None],th,-((np.arctan2(yy,-(V[F][...,0]-.012))))); w=np.clip(.5+th/np.radians(205),0,1); uvf[...,0]=np.where(fr[:,None],(4+w*392),(404+w*392))/1024; uvf[...,1]=(4+(.565-zz)/(.565-hb)*504)/512
    u=ph[F]/(2*np.pi)+.5; wr=(np.ptp(u,axis=1)>.5); q=u[wr]; u[wr]=np.where(q<.5,q+1,q); uvf[arm,:,0]=((808+np.clip(u/1.12,0,1)*208)/1024)[arm]; uvf[arm,:,1]=((4+np.clip(t[F]/tl,0,1)*392)/512)[arm]
    fold_id=np.repeat(np.arange(len(F))[:,None],3,1); at_=np.column_stack([V,N,t,ph,m['a']]); A,M=at.maps(F,uvf,at_); fi,_=None,None
    ix=np.arange(1024)[None].repeat(512,0); G=dict(x=A[...,0],y=A[...,1],z=A[...,2],n=A[...,3:6],arm=ix>=806,fr=ix<402,t=A[...,6]); G['s']=np.where(G['y']>=0,1,-1); X_=(ix-808)/208*1.12-.5; G['ph']=X_*2*np.pi; G['tl']=tl; G['hb']=hb; G['px']=.0015
    lf=np.where(G['fr'],samp(fold(3),.5+G['y']/.62,(.565-G['z'])/.72),samp(fold(4),.5+G['y']/.62,(.565-G['z'])/.72)); ls=samp(fold(6,60,150,.40),(X_+.5)%1,np.clip(G['t']/2,0,1),True); r=np.random.default_rng(2); G['l']=1+np.where(G['arm'],ls,lf)+r.normal(0,.018,ix.shape); G['l']*=np.where(G['arm'],1.03-.05*G['t'],1.05-.12*(.55-G['z'])/.7)
    C=paint(G); at.put(M,C); V2,W2,uv,F2,i=split_uv(V,m['W'],F,uvf); P=[(V2,N[i],uv,F2,W2)]; x,y=806,404
    for mesh,im,wfun in trim:
        im=np.asarray(im.convert('RGB') if isinstance(im,Image.Image) else im,float); h,w_=im.shape[:2]
        if x+w_+4>1022: x,y=806,y+RH[0]+8
        RH[0]=h; f=at.swatch(x+4,y+4,im); x+=w_+8; P.append((mesh['V'],mesh['N'],f(mesh['uv']),mesh['F'],wfun(mesh['V']) if wfun else near(mesh['V'],V,m['W'])))
    return P,at
RH=[0]
def legparts(m,paint,bg,shoe,extra=()):
    """trousers (one picture for both legs), shoes and extra pieces: 512x512"""
    V,F=m['V'],m['F']; N=out_n(V,F); at=Atlas(512,512,bg); z0,z1=V[:,2].max(),V[:,2].min(); zz=[-.934*1.1,-.453,0,.1]; an=m['an']; u=an[F]/(2*np.pi)+.5; wr=np.ptp(u,axis=1)>.5; q=u[wr]; u[wr]=np.where(q<.5,q+1,q); uvf=np.stack([(4+np.clip(u/1.12,0,1)*272)/512,(4+(z0-V[F][...,2])/(z0-z1)*504)/512],2)
    n=512; A,M=at.maps(F,uvf,np.column_stack([V,N])); ix=np.arange(n)[None].repeat(n,0); X_=(ix-4)/272*1.12-.5; G=dict(x=A[...,0],y=np.abs(A[...,1]),z=A[...,2],n=A[...,3:6],an=X_*2*np.pi); r=np.random.default_rng(1); lf=samp(fold(8,46,150,.45),(X_+.5)%1,np.clip(-G['z']/1.05,0,1),True)+samp(fold(9,24,100,.4,True),(X_+.5)%1,np.clip(-G['z']/1.05,0,1),True); G['l']=(1+lf+r.normal(0,.02,ix.shape))*(1.04+.13*G['z']); G['z1']=z1; at.put(M,paint(G)); V2,W2,uv,F2,i=split_uv(V,m['W'],F,uvf); P=[(V2,N[i],uv,F2,W2)]
    f=at.swatch(294,8,shoe.resize((210,210),Image.LANCZOS))
    for k in('shoel','shoer'): p=E.M[k]; P.append((p[0]*1.,p[1],f(np.column_stack([p[2][:,0],p[2][:,1]*512/260])),np.array(p[3]),p[4]))
    for g in extra: P.append(g(at))
    return P,at
def shoeim(up,sole,mark,dark,lace,edge=None,plain=False):
    """same layout as the first shoes: along the shoe x half way round"""
    w,h=512,512; im=Image.new('RGB',(w,h),up); d=ImageDraw.Draw(im); r=lambda j:int(j/16*h)
    for a,b in((0,4),(12,16)): d.rectangle([0,r(a),w,r(b)],fill=sole)
    if edge:
        for j in(3.1,12.9): d.line([(0,r(j)),(w,r(j))],fill=edge,width=14)
    for j in(4.1,11.9): d.line([(0,r(j)),(w,r(j))],fill=dark,width=4)
    for sg in(0,1):
        f=(lambda j:r(j)) if sg==0 else (lambda j:r(16-j))
        if mark:
            for k in range(3): x=w*(.40+k*.075); d.line([(x,f(4.5)),(x+26,f(6.7))],fill=mark,width=13)
        d.line([(w*.13,f(4.2)),(w*.16,f(6.2)),(w*.10,f(7.4))],fill=dark,width=4); d.line([(w*.74,f(4.2)),(w*.68,f(6.0)),(w*.66,f(8))],fill=dark,width=4)
    if not plain or lace:
        for k in range(6): x=w*(.39+k*.048); d.line([(x,r(6.7)),(x+6,r(9.3))],fill=lace,width=9 if not plain else 5); d.line([(x+8,r(6.7)),(x+14,r(9.3))],fill=dark,width=3)
    d.ellipse([w*.02,r(6.8),w*.30,r(9.2)],fill=(30,28,36)); im=im.filter(ImageFilter.GaussianBlur(1.2)); return im.crop((0,0,512,260))
def shoefix(im): return im
