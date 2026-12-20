"""T-shirt, trousers and shoes built around the posed body (all new geometry)."""
import measure; from body import *; import build
from PIL import ImageChops
def clip(A,F,s):
    """cut triangles where attribute-space scalar s(A)<0; new vertices are interpolated"""
    v=s(A); A=[*A]; out=[]; cache={}
    def cut(i,j):
        k=(min(i,j),max(i,j))
        if k not in cache: t=v[i]/(v[i]-v[j]); cache[k]=len(A); A.append(A[i]*(1-t)+A[j]*t)
        return cache[k]
    for t in F:
        p=[]
        for a in range(3):
            i,j=t[a],t[(a+1)%3]
            if v[i]>=0: p.append(i)
            if (v[i]>=0)!=(v[j]>=0): p.append(cut(i,j))
        for a in range(1,len(p)-1): out.append((p[0],p[a],p[a+1]))
    A=np.array(A); F=np.array(out); u,inv=np.unique(F,return_inverse=True); return A[u],inv.reshape(-1,3)
def edges(F): return np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0)
def border(F):
    e=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); u,c=np.unique(e,axis=0,return_counts=True); return np.unique(u[c==1])
def lap(V,F,n,w=.5,keep=None):
    e=edges(F); V=V.copy(); c=np.zeros(len(V)); np.add.at(c,e.ravel(),1)
    for _ in range(n):
        a=np.zeros_like(V); np.add.at(a,e[:,0],V[e[:,1]]); np.add.at(a,e[:,1],V[e[:,0]]); q=V*(1-w)+w*a/np.maximum(c,1)[:,None]
        if keep is not None: q[keep]=V[keep]
        V=q
    return V
def tau(V,F,n):
    """smooth without shrinking; open edges are smoothed only along themselves"""
    e=edges(F); b=np.zeros(len(V),bool); b[border(F)]=True; q=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); u,c=np.unique(q,axis=0,return_counts=True); be=u[c==1]; ie=e
    V=V.copy()
    for k in range(2*n):
        a=np.zeros_like(V); d=np.zeros(len(V))
        for E_,m in((ie,~b),(be,b)):
            for s,t in((0,1),(1,0)): j=m[E_[:,s]]; np.add.at(a,E_[j,s],V[E_[j,t]]); np.add.at(d,E_[j,s],1)
        w=.5 if k%2==0 else -.52; V=V+w*(a/np.maximum(d,1)[:,None]-V)*(d>0)[:,None]
    return V
def out_n(V,F):
    N=normals(V,F); m=np.unique(F); return -N if (N[m]*(V[m]-V[m].mean(0))).sum(1).mean()<0 else N
def gs(a,sg,ax,wrap):
    r=int(3*sg+1); k=np.exp(-.5*(np.arange(-r,r+1)/sg)**2); k/=k.sum(); p=[(0,0)]*a.ndim; p[ax]=(r,r); return np.apply_along_axis(lambda x:np.convolve(x,k,'valid'),ax,np.pad(a,p,mode='wrap' if wrap else 'edge'))
def split_uv(V,W,F,uvf):
    """per-corner uv -> welded vertices"""
    C=np.concatenate([uvf.reshape(-1,2).round(6),F.reshape(-1,1)],1); u,inv=np.unique(C,axis=0,return_inverse=True); i=u[:,2].astype(int); return V[i],W[i],u[:,:2],inv.reshape(-1,3),i
NK={}
def neck(P):
    '''>0 = covered by the shirt: a sloping neckline inside a cylinder round the neck'''
    z=NK['zb']+(NK['zf']-NK['zb'])*np.clip((P[:,0]-NK['xb'])/(NK['xf']-NK['xb']),-.3,1.3); r=np.hypot((P[:,0]-(NK['xb']+NK['xf'])/2)/((NK['xf']-NK['xb'])/2+.030),P[:,1]/.078)-1; return np.maximum(z-P[:,2],r*.08)
def neckfit(X,d):
    b=d['g_body']&(np.abs(X[:,1])<.012); f=lambda z,fn:fn(X[b&(np.abs(X[:,2]-z)<.008)][:,0]); NK.update(xb=f(.505,np.min),xf=f(.455,np.max),zb=.512,zf=.468); print('neck',{k:round(float(v),3) for k,v in NK.items()})
def shirt(X,W,ids,Jp,d):
    ix=[ids.index(k) for k in(32,22,33,23,34,24)]; F=d['F'][d['g_helper-tights'][d['F']].all(1)]; A=np.hstack([X,W]); hem=-.085; hb=-.140; tl=.66
    def arm(P):
        o=[]
        for k in(30,20):
            a,b=Jp[k+2],Jp[k+3]; u=b-a; o.append(((P-a)@u)/(u@u))
        return np.where(P[:,1]>0,o[0],o[1])
    aw=lambda A:A[:,[3+i for i in ix]].sum(1)
    A,F=clip(A,F,lambda A:A[:,2]-hem-(0)+9*(aw(A)>.5)); A,F=clip(A,F,lambda A:np.where(aw(A)>.35,tl-arm(A[:,:3]),1.))
    A,F=clip(A,F,lambda A:neck(A[:,:3]))
    V,WW=A[:,:3],A[:,3:]; B=border(F); kp=np.zeros(len(V),bool); kp[B]=True; V=tau(V,F,12); a=aw(A); N=out_n(V,F); t=arm(V)
    # torso: hang straight down from the chest
    c=np.array([.012,0]); V[:,2]=np.where((V[:,2]<.06)&(a<.3),.06+(V[:,2]-.06)*((.06-hb)/(.06-hem)),V[:,2]); TV=X[d['g_helper-tights']&(W[:,[ids.index(k) for k in(32,33,34,22,23,24)]].sum(1)<.3)]; hem=hb; ta=np.arctan2(TV[:,1],TV[:,0]-c[0]); tR=np.hypot(TV[:,0]-c[0],TV[:,1]); th=np.arctan2(V[:,1],V[:,0]-c[0]); R=np.hypot(V[:,0]-c[0],V[:,1]); tor=a<.30; na,nz=72,64; zg=np.linspace(hem-.01,.46,nz); ag=(np.arange(na)+.5)/na*2*np.pi-np.pi; T=np.zeros((nz,na))
    for i,z in enumerate(zg):
        m=np.abs(TV[:,2]-z)<.025
        dd=np.abs((ag[:,None]-ta[m][None]+np.pi)%(2*np.pi)-np.pi); w=np.exp(-(dd/.12)**2)*np.exp(-((TV[m,2]-z)/.011)**2)[None]*np.exp(np.clip((tR[m]-.2)/.012,-30,8))[None]+1e-30; T[i]=(w*tR[m][None]).sum(1)/w.sum(1)
    H_=T.copy(); 
    for i in range(nz-2,-1,-1):
        if zg[i]<.34: H_[i]=np.maximum(H_[i],H_[i+1]*.9965)
    ease=np.interp(zg,[hem,.05,.25,.40,.46],[.021,.018,.013,.010,.008])[:,None]; H_=gs(gs(H_+ease,2.2,1,True),2,0,False); H_=np.maximum(H_,T+.008)
    fi=np.clip((V[:,2]-zg[0])/(zg[-1]-zg[0])*(nz-1),0,nz-1.001); i0=fi.astype(int); g=fi-i0; fj=((th+np.pi)/(2*np.pi)*na-.5)%na; j0=fj.astype(int)%na; h=fj-np.floor(fj); j1=(j0+1)%na; Rt=(H_[i0,j0]*(1-h)+H_[i0,j1]*h)*(1-g)+(H_[i0+1,j0]*(1-h)+H_[i0+1,j1]*h)*g
    low=np.clip((.02-V[:,2])/.14,0,1); Rt=Rt+low*(.0045*np.sin(th*7+1)+.003*np.sin(th*12+V[:,2]*30)); P=np.column_stack([c[0]+np.cos(th)*Rt,np.sin(th)*Rt,V[:,2]])
    Q=V+N*.010; sl=np.zeros_like(V)
    for s,k in((1,30),(-1,20)):
        m=V[:,1]*s>0; a0,b0=Jp[k+2],Jp[k+3]; u=(b0-a0); ax=a0+np.outer(np.clip(t,-.3,1),u); r=V-ax; rn=np.linalg.norm(r,axis=1,keepdims=True); ph=np.arctan2(r@np.cross(u,[1,0,0.])/np.linalg.norm(u),r[:,0]); e=np.interp(t,[0,.3,tl],[.010,.015,.020])+.003*np.sin(ph*4+t*9)*np.clip(t*2,0,1); sl[m]=(V+r/np.maximum(rn,1e-6)*e[:,None])[m]
    wt=np.clip((.30-a)/.22,0,1)*np.clip((.455-V[:,2])/.07,0,1); wa=np.clip((a-.55)/.35,0,1)*np.clip((t-.05)/.2,0,1); Y=Q*(1-wt-wa)[:,None]*1.+P*wt[:,None]+sl*wa[:,None]; Y=tau(Y,F,4)
    b=border(F); b=b[(Y[b,2]>.38)&(np.abs(Y[b,1])<.13)]; c0=Y[b].mean(0); an=np.arctan2(Y[b,1]-c0[1],Y[b,0]-c0[0]); o=np.argsort(an); n_=72; g_=np.linspace(-np.pi,np.pi,n_,endpoint=False); Q_=np.stack([np.interp(g_,an[o],Y[b][o,i],period=2*np.pi) for i in range(3)],1)
    for _ in range(40): Q_=.5*Q_+.25*(np.roll(Q_,1,0)+np.roll(Q_,-1,0))
    mv=np.zeros_like(Y); mv[b]=np.stack([np.interp(an,g_,Q_[:,i],period=2*np.pi) for i in range(3)],1)-Y[b]; dd=np.linalg.norm(Y[:,None]-Y[b][None],axis=2); j=dd.argmin(1); Y=Y+mv[b][j]*np.exp(-(dd.min(1)/.03)**2)[:,None]; NK['curve']=Q_
    n=out_n(Y,F); fr=(n[F].mean(1)[:,0]>0); u=np.clip(.5+Y[:,1]/.80,0,1); v=np.clip((.56-Y[:,2])/.70,0,1); uvf=np.stack([u[F]*.5+np.where(fr,0,.5)[:,None],v[F]],2); bk=~fr; 
    uvf[bk,:,0]=.5+(.5-Y[F[bk],1]/.80)*.5
    V2,W2,uv,F2,i=split_uv(Y,WW,F,uvf); return V2,W2,uv,F2,n[i]
def collar(r):
    Y,_,_,F,_=r; k=np.round(Y,5); u,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.ravel(); G_=inv[F]; b=border(G_); P=u[b]; P=P[(P[:,2]>.38)&(np.abs(P[:,1])<.13)]; c=P.mean(0); a=np.arctan2(P[:,1]-c[1],P[:,0]-c[0]); o=np.argsort(a); P=P[o]; a=a[o]; n=40; g=np.linspace(-np.pi,np.pi,n,endpoint=False); Q=np.stack([np.interp(g,a,P[:,i],period=2*np.pi) for i in range(3)],1)
    pass
    Q=NK['curve'][::2]; n=len(Q); c=Q.mean(0)
    d=Q-c; d[:,2]=0; d/=np.linalg.norm(d,axis=1,keepdims=True); up=np.array([0,0,1.]); pr=[(.0075,-.008),(.0075,.001),(.0025,.0075),(-.0045,.0065),(-.0075,-.006)]; V=np.concatenate([Q+d*a_+up*b_ for a_,b_ in pr]); N=np.concatenate([d*x+up*z for x,z in((1,.1),(.9,.5),(.2,1),(-.6,.8),(-1,0))]); f=[]
    for j in range(4):
        for i in range(n): p,q=j*n+i,j*n+(i+1)%n; f+=[(p,q,q+n),(p,q+n,p+n)]
    return V[:,[1,0,2]],N[:,[1,0,2]],np.zeros((len(V),2)),np.array(f),clay.flat((37,25,62))
def folds(h,w,seed,n,ln,am,vert=False):
    r=np.random.default_rng(seed); o=np.zeros((h,w))
    for _ in range(n):
        m=Image.new('L',(w,h)); x,y=r.random()*w,r.random()*h; a=r.normal(np.pi/2 if vert else .6,.5)*r.choice([-1,1]); L=ln*(.5+r.random()); pts=[(x+np.cos(a)*L*t+r.normal(0,L*.05),y+np.sin(a)*L*t+r.normal(0,L*.05)) for t in np.linspace(0,1,5)]; ImageDraw.Draw(m).line(pts,fill=255,width=int(8+r.random()*14),joint='curve'); b=np.array(m.filter(ImageFilter.GaussianBlur(9+r.random()*9)),float)/255; o+=am*(b-np.roll(b,(9,9),(0,1)))*r.choice([1,1,-1])
    return o
def shirttex():
    h,w=1024,2048; r=np.random.default_rng(2); lf=folds(h,w//2,3,36,260,.42); l=1+np.concatenate([lf,lf[:,::-1]],1)+(np.array(Image.fromarray((r.random((h//2,w//2))*255).astype('u1')).resize((w,h),Image.BILINEAR),float)/255-.5)*.05; yy=np.linspace(0,1,h)[:,None]; l=l*(1.10-.22*yy); a=np.array([50,34,84.])*l[...,None]; im=Image.fromarray(a.clip(0,255).astype('u1')).convert('RGBA'); px=lambda m:int(m/.80*(w/2)); pz=lambda z:int((.56-z)/.70*h)
    n=build.dog(); wd=px(.235); ht=int(n.height*pz(.56-.70*0-0)*0+n.height*wd/n.width*(h/.70)/((w/2)/.80)); n=n.resize((wd,ht),Image.LANCZOS); n=build.neon(n.getchannel('A'),n,build.grad(10,10)); im.alpha_composite(n,(w//4-n.width//2,pz(.205)-n.height//2))
    g=build.word(150); ww=px(.30); g=g.resize((ww,int(ww*.40*(h/.70)/((w/2)/.80))),Image.LANCZOS); g=build.neon(g,build.grad(*g.size),build.grad(10,10)); im.alpha_composite(g,(3*w//4-g.width//2,pz(.30)-g.height//2))
    a=np.array(im,float); a[...,:3]*=np.clip(l,.75,1.25)[...,None]**.5; return a.clip(0,255).astype('u1')
def pants(X,W,ids,Jp,d):
    F=d['F'][d['g_helper-tights'][d['F']].all(1)]; A=np.hstack([X,W]); ft=[3+ids.index(k) for k in(43,44,53,54)]; arm=[3+ids.index(k) for k in(32,33,34,22,23,24)]
    A,F=clip(A,F,lambda A:-.055-A[:,2]); A,F=clip(A,F,lambda A:.2-A[:,arm].sum(1)); A,F=clip(A,F,lambda A:A[:,2]+.900)
    V,WW=A[:,:3].copy(),A[:,3:].copy(); kp=np.zeros(len(V),bool); V=tau(V,F,8); z=V[:,2]; sd=np.where(V[:,1]>=0,1,-1); k=np.array([Jp[1]*0,Jp[41],Jp[42],Jp[43]]); zz=[-.934,-.453,0,.1]; ay=np.interp(z,zz,[.170,.140,.112,.112]); ax=np.interp(z,zz,[-.004,.020,.012,.012]); dx=V[:,0]-ax; dy=V[:,1]*sd-ay; r=np.hypot(dx,dy); an=np.arctan2(dx,dy)
    Rm=np.interp(z,[-.925,-.75,-.60,-.45,-.30,-.18,-.10],[.074,.073,.075,.079,.078,.04,0]); inner=np.clip((np.abs(an)-1.9)/.8,0,1); up=np.clip((z+.16)/.10,0,1); e=.010*(1-up*inner)+.004; R=np.maximum(r+e,Rm+.3*np.maximum(r-Rm,0)); R=np.maximum(R,r+.006)
    R=np.maximum(R,.074+.016*np.clip((-.72-z)/.12,0,1)*np.clip(-np.sin(an),0,1)**2*(z<-.6)); kb=np.clip((-.74-z)/.08,0,1); R=R*(1-kb)+kb*np.maximum(.074+.016*np.clip(-np.sin(an),0,1)**2,r*.0+.074); lo=np.clip((-.70-z)/.2,0,1); R=R+lo*np.clip((z+.899)/.05,0,1)*(.0045*np.sin(z*95+an*1.5)+.003*np.sin(an*3+z*60))+np.exp(-((z+.45)/.06)**2)*.003*np.sin(z*130+an); cr=up*inner; nx=ax+np.sin(an)*R; ny=ay+np.cos(an)*R; ny=np.where(np.abs(V[:,1])<.004,0,np.maximum(ny,.0015)); Y=np.column_stack([nx,ny*sd,z]); N=out_n(V,F); hip=np.clip((z+.12)/.08,0,1)[:,None]; Y=Y*(1-hip)+(V+N*.011)*hip
    Y[:,2]=np.where(z<-.5,-.5+(z+.5)*(.512/.400),z); Y=tau(Y,F,3); fo=WW[:,[ids.index(c) for c in(43,44)]].sum(1); a=an/(2*np.pi)+.5; uvf=np.stack([a[F],np.clip((.04-Y[:,2])/1.07,0,1)[F]],2); wr=np.ptp(uvf[...,0],axis=1)>.5; q=uvf[wr,:,0]; uvf[wr,:,0]=np.where(q<.5,q+1,q); uvf[...,0]=uvf[...,0]*.98+.01*0
    n=out_n(Y,F); V2,W2,uv,F2,i=split_uv(Y,WW,F,uvf); return V2,W2,uv,F2,n[i]
def pantstex():
    h,w=1024,512; l=1+folds(h,w,8,46,130,.45)+folds(h,w,9,24,90,.4,True); yy=np.linspace(0,1,h)[:,None]; xx=np.arange(w)[None]/w; l=l*(1.06-.16*yy); r=np.random.default_rng(1); tw=(r.random((h,w))-.5)*.07; l=l+tw; a=np.array([38,44,72.])*l[...,None]
    s=np.exp(-((xx-.5)/.016)**6)[...,None]; a=a*(1-s)+np.array([138,58,196.])*(l[...,None]*.95)*s; im=Image.fromarray(a.clip(0,255).astype('u1')).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA')
    v=lambda z:(.04-z)/1.07*h; d.line([(w*.62,v(-.10)),(w*.60,v(-.16)),(w*.535,v(-.23))],fill=(14,16,30,230),width=4); d.line([(w*.625,v(-.10)),(w*.605,v(-.16)),(w*.54,v(-.23))],fill=(70,80,120,120),width=2)
    d.rounded_rectangle([w*.20,v(-.150),w*.36,v(-.275)],8,outline=(16,18,34,230),width=4); d.rounded_rectangle([w*.21,v(-.155),w*.35,v(-.270)],6,outline=(70,80,120,110),width=1); return np.array(im)
def shoes(X,W,ids,Jp,d):
    b=d['g_body']; out=[]
    for s,k in((1,40),(-1,50)):
        m=b&(W[:,ids.index(k+3)]+W[:,ids.index(k+4)]>.6)&(X[:,1]*s>0)&(X[:,2]<-.97); P=X[m]; x0,x1=P[:,0].min()-.004,P[:,0].max()+.014; n=18; q=12; V=[];U=[];WW=[]
        for i in range(n):
            t=i/(n-1); t=.5-.5*np.cos(np.pi*t); x=x0+(x1-x0)*t; mm=np.abs(P[:,0]-np.clip(x,x0+.018,x1-.022))<.014; yc=(P[mm,1].min()+P[mm,1].max())/2; hw=np.ptp(P[mm,1])/2+.007; e=min(np.sqrt(max(1-((t-.14)/.14)**2,0)) if t<.14 else 1,np.sqrt(max(1-((t-.72)/.28)**2,0)) if t>.72 else 1); hw=hw*max(e,.48 if t<.14 else .30); top=np.interp(t,[0,.06,.16,.30,.42,.60,.80,.93,1],[.046,.064,.088,.098,.088,.066,.055,.049,.042]); fl=-1.044; sole=.026; toe=np.interp(t,[.8,1],[0,.010])
            pr=[(-.0,0),(-.80,0),(-1.04,.004),(-1.05,sole*.6),(-1.04,sole),(-.99,sole+.003),(-.93,sole+.55*(top-sole)),(-.62,sole+.88*(top-sole)),(0,top)]; pr=pr+[(-a,z) for a,z in pr[-2::-1]]
            for j,(a,z) in enumerate(pr): V.append((x,yc+a*hw*(1 if z<sole+.01 else 1),fl+max(z,toe))); U.append((.01+.98*t,min(j,len(pr)-1-j)/(len(pr)-1)))
            q=len(pr); wt=np.zeros((q,W.shape[1])); c=np.clip((x-.10)/.06,0,1); wt[:,ids.index(k+3)]=1-c; wt[:,ids.index(k+4)]=c; WW.append(wt)
        F=[]
        for i in range(n-1):
            for j in range(q-1): a=i*q+j; F+=[(a,a+q,a+q+1),(a,a+q+1,a+1)]
        for e0 in(0,(n-1)*q): F+=[f_ if e0==0 else f_[::-1] for j in range(q//2) for f_ in((e0+j,e0+j+1,e0+q-2-j),(e0+j,e0+q-2-j,e0+q-1-j)) if len(set(f_))==3]
        V=np.array(V); F=np.array(F); out.append((V,np.vstack(WW),np.array(U),F,out_n(V,F)))
    return out
def shoetex():
    w,h=512,512; im=Image.new('RGB',(w,h),(226,228,232)); d=ImageDraw.Draw(im); r=lambda j:int(j/16*h)
    for a,b in((0,4),(12,16)): d.rectangle([0,r(a),w,r(b)],fill=(205,208,214))
    for j in(3.1,12.9): d.line([(0,r(j)),(w,r(j))],fill=(40,190,215),width=14)
    for j in(4.1,11.9): d.line([(0,r(j)),(w,r(j))],fill=(120,124,134),width=4)
    for sg in(0,1):
        f=(lambda j:r(j)) if sg==0 else (lambda j:r(16-j))
        for k in range(3): x=w*(.40+k*.075); d.line([(x,f(4.5)),(x+26,f(6.7))],fill=(40,190,215),width=13)
        d.line([(w*.13,f(4.2)),(w*.16,f(6.2)),(w*.10,f(7.4))],fill=(176,180,190),width=4); d.line([(w*.74,f(4.2)),(w*.68,f(6.0)),(w*.66,f(8))],fill=(170,174,184),width=4)
    d.rectangle([w*.36,r(6.9),w*.66,r(9.1)],fill=(210,213,220))
    for k in range(6): x=w*(.39+k*.048); d.line([(x,r(6.7)),(x+6,r(9.3))],fill=(246,247,250),width=9); d.line([(x+8,r(6.7)),(x+14,r(9.3))],fill=(140,145,156),width=3)
    d.ellipse([w*.02,r(6.8),w*.30,r(9.2)],fill=(40,42,56)); im=im.filter(ImageFilter.GaussianBlur(1.2)); return np.array(im.convert('RGBA'))
def mouthplug(P,F,zm):
    '''dark strip just behind the parted lips'''
    a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; xs=np.linspace(-.027,.027,15); dep=[]
    for px in xs:
        v=[]
        for z in np.arange(zm-.0045,zm+.0045,.0003):
            D=(b[:,0]-a[:,0])*(c[:,2]-a[:,2])-(c[:,0]-a[:,0])*(b[:,2]-a[:,2]); D=np.where(abs(D)<1e-14,1e-14,D); w1=((px-a[:,0])*(c[:,2]-a[:,2])-(c[:,0]-a[:,0])*(z-a[:,2]))/D; w2=((b[:,0]-a[:,0])*(z-a[:,2])-(px-a[:,0])*(b[:,2]-a[:,2]))/D; h=(w1>=0)&(w2>=0)&(w1+w2<=1); y=(a[:,1]*(1-w1-w2)+b[:,1]*w1+c[:,1]*w2)[h]
            if len(y) and y.max()>.07: v.append(y.max())
        dep.append(min(v)-.0020)
    V=np.array([(x,y,zm+s*.0045) for s in(-1,1) for x,y in zip(xs,dep)]); n=len(xs); return V,np.tile([0,1.,0],(2*n,1)),np.zeros((2*n,2)),np.array([f for i in range(n-1) for f in((i,i+1,i+n+1),(i,i+n+1,i+n))]),clay.flat((44,22,20))
def build_all(tone=True):
    measure.apply(); d=dict(np.load(f'{H}/bl/human_final.npz')); X,W,ids,Jp=pose(d); neckfit(X,d); hp,lm=parts(d); E=lm['eye']; off=.678-E; V=G(d['V'].astype(float)); nose=V[d['g_body']&(V[:,2]>1.6)][:,0].max()
    zm=lambda z:np.interp(z,[0,.965,1.10,1.25,1.441,1.50,1.58,1.644,3],[-.965,0,.130,.275,.449,.500,.573,1.644+off,3+off]); fx=lambda z:np.interp(z,[.9,1.1,1.45,1.60,1.66],[0,.0,-.004,.145-nose,.145-nose]); sw=lambda V:V[:,[1,0,2]]; out={}
    sh_=shirt(X,W,ids,Jp,d); P,N,uv,F,t=hp[0]; A=np.hstack([X,N,uv]); zc=NK['curve']; th_=lambda P:np.arctan2(P[:,1]-zc[:,1].mean(),P[:,0]-zc[:,0].mean()); ga=np.arctan2(zc[:,1]-zc[:,1].mean(),zc[:,0]-zc[:,0].mean()); oo=np.argsort(ga); nz_=lambda P:np.interp(th_(P),ga[oo],zc[oo,2],period=2*np.pi); nr_=lambda P:np.interp(th_(P),ga[oo],np.hypot(*(zc[oo,:2]-zc[:,:2].mean(0)).T),period=2*np.pi); fld=lambda A:np.where(A[:,2]>.545,1.,np.minimum(A[:,2]-nz_(A)+.010,nr_(A)+.002-np.hypot(*(A[:,:2]-zc[:,:2].mean(0)).T)+.0)); F=F[(X[F][:,:,2]>.36).all(1)&(np.abs(X[F][:,:,1])<.2).all(1)]; A,F=clip(A,F,fld); out['head']=(sw(A[:,:3]),A[:,3:6],A[:,6:8],F,t); out['mouth']=mouthplug(sw(A[:,:3]),F,.6057)
    for i,n in enumerate(['eyel','eyer','cap','locks','glass','lensl','lensr']): P,N,uv,F,t=hp[i+1]; Q=np.array(P,float); z=Q[:,2].copy(); Q[:,1]+=fx(z); Q[:,2]=zm(z); out[n]=(Q,N,uv,F,t)
    am=[ids.index(k) for k in(32,33,34,35,36,22,23,24,25,26)]; F=d['F'][(d['g_body']&(W[:,am].sum(1)>.5))[d['F']].all(1)]; tt=np.where(X[:,1]>0,((X-Jp[32])@(Jp[33]-Jp[32]))/((Jp[33]-Jp[32])**2).sum(),((X-Jp[22])@(Jp[23]-Jp[22]))/((Jp[23]-Jp[22])**2).sum()); F=F[(tt[F]>.52).all(1)]; N=np.zeros_like(X); bf=d['F'][d['g_body'][d['F']].all(1)]; N=out_n(X,bf); out['arms']=(sw(X),sw(N),np.zeros((len(X),2)),F,clay.flat(tuple(int(v) for v in TONE*.96)))
    raw={}; out['collar']=None
    for n,fn,tx in(('shirt',shirt,shirttex),('pants',pants,pantstex)): Y,w_,uv,F,N=sh_ if n=='shirt' else fn(X,W,ids,Jp,d); raw[n]=(Y,w_,uv,F,N); out[n]=(sw(Y),sw(N),uv,F,tx())
    out['collar']=collar(raw['shirt']); st=shoetex()
    for n,(Y,w_,uv,F,N) in zip(('shoel','shoer'),shoes(X,W,ids,Jp,d)): raw[n]=(Y,w_,uv,F,N); out[n]=(sw(Y),sw(N),uv,F,st)
    return out
if __name__=='__main__':
    o=build_all(); print({k:(len(np.unique(v[3])),len(v[3])) for k,v in o.items()}); p=list(o.values()); c=(0,.02,-.12); a=sheet(p,[(y,c,400) for y in(0,40,90,180)],(460,800),None,None,None); mz=sheet(p,[(0,(0,.1,.602),7000),(30,(0,.1,.602),7000)],(460,300),None,None,f'{H}/skin/mouth.png'); hc=(0,.05,.63); b=sheet(p,[(y,hc,1150) for y in(0,35,90,180)],(460,460),None,None,None)
    im=Image.new('RGB',(1840,1260)); im.paste(b,(0,0)); im.paste(a,(0,460)); im.save(f'{H}/skin/dress.png')
