import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *; import clay,build
from build import tps,samp,inpaint,blurmask
TONE=np.array([194,148,120.])
MEAS={}
from PIL import ImageDraw,ImageFilter
def refhalf():
    r=np.array(Image.open(f'{H}/skin/ref.webp').convert('RGB').crop((0,0,293,520)),float)
    m=Image.new('L',(293,520)); d=ImageDraw.Draw(m)
    for pts,w in(([(138,244),(176,234),(196,226)],24),([(192,226),(277,226)],9),([(193,224),(199,264)],11),([(199,266),(268,266)],10),([(268,266),(279,228)],11),([(274,232),(293,232)],14)): d.line(pts,fill=255,width=w)
    L=Image.new('L',(293,520)); ImageDraw.Draw(L).polygon([(196,227),(276,227),(267,265),(200,264)],fill=255); r=r*(1+.3*blurmask(L,1.5)); r=inpaint(r,np.array(m)>0)
    q=Image.new('L',(293,520)); ImageDraw.Draw(q).polygon([(256,302),(293,302),(293,321),(256,321)],fill=255); r=inpaint(r,np.array(q)>0)
    g=TONE/np.median(r[275:300,180:225].reshape(-1,3),0); r=r*g; l=r.mean(2,keepdims=True); r=np.where(l<60,l*np.array([1.,.93,.88]),r)
    hi=TONE.mean()*1.12; l=r.mean(2,keepdims=True); r=np.where(l>hi,r*((hi+(l-hi)*.35)/np.maximum(l,1)),r)
    e=Image.new('L',(293,520)); ImageDraw.Draw(e).polygon([(52,235),(124,235),(128,300),(126,360),(60,372),(48,330)],fill=255); k=blurmask(e,5); r=r*(1-k)+TONE*.97*k
    q=Image.new('L',(293,520)); ImageDraw.Draw(q).polygon([(248,363),(268,351),(293,347),(293,379),(268,377)],fill=255); k=blurmask(q,2); l=r.mean(2,keepdims=True); r=r*(1-k)+k*(l*.55+62)*np.array([1.22,.90,.88])
    ml=Image.new('L',(293,520)); ImageDraw.Draw(ml).line([(247,363),(270,362),(293,363)],fill=200,width=2); k=blurmask(ml,1); r=r*(1-k)+k*np.array([52,26,24.])
    y=np.arange(520)[:,None,None]; k=np.clip((y-452)/14.,0,1); r=r*(1-k)+TONE*.95*k
    return r.clip(0,255)
def landmarks(d):
    """walk down the midline profile: nose tip, nose base, lips, mouth line, chin"""
    V=d['V'][d['g_body']]; E=d['V'][d['g_joint-l-eye']].mean(0)[2]; p=V[(np.abs(V[:,0])<.0035)&(V[:,1]<-.05)]; z=p[:,2]; f=-p[:,1]
    zz=np.arange(E-.17,E,.0005); ff=np.array([f[np.abs(z-q)<.0025].max() if (np.abs(z-q)<.0025).any() else np.nan for q in zz]); ok=~np.isnan(ff); ff=np.interp(zz,zz[ok],ff[ok])
    def pick(lo,hi,fn): m=(zz>=lo)&(zz<=hi); return zz[m][fn(ff[m])]
    T=pick(E-.065,E-.02,np.argmax); U=pick(T-.036,T-.018,np.argmax); fT,fU=(ff[np.abs(zz-q).argmin()] for q in(T,U)); w=(zz<T)&(zz>U); B=zz[w][((fU+(fT-fU)*(zz[w]-U)/(T-U))-ff[w]).argmax()]
    Lw=pick(U-.026,U-.009,np.argmax); Mo=pick(Lw,U,np.argmin); D=pick(Lw-.022,Lw-.005,np.argmin); C=pick(D-.030,D-.005,np.argmax); cf=ff[np.abs(zz-C).argmin()]; bt=zz[(zz<=C)&(ff>cf-.022)].min()
    return dict(eye=E,tip=T,base=B,upper=U,mouth=Mo,lower=Lw,chin=C,bottom=bt)
def headuv(d,V,lm):
    """angle around the head + height -> reference half image"""
    e=d['V'][d['g_joint-l-eye']].mean(0); cy=-.045; th=lambda x,y:np.degrees(np.arctan2(np.abs(x),-(y-cy)))
    E,T,M,C,B=lm['eye'],lm['tip'],lm['mouth'],lm['chin'],lm['base']; te=th(e[0],e[1]-.012); bt=lm['bottom']
    al_=np.load(f'{H}/bl/marks.npz')['ala']; S_=[(th(al_[0],al_[1])+1.0,al_[2]),(0,E+.012),(te,E),(te-9,E-.002),(te+10,E),(0,E),(0,T),(0,B),(15,M),(0,M),(0,lm['lower']-.004),(0,bt),(40,bt+.012),(64,M-.008),(70,E-.02),(62,E-.005),(90,E+.012),(104,E-.02),(180,E-.075),(120,E-.070),(0,E+.135),(90,E+.135),(180,E+.135),(180,E+.04),(0,bt-.03),(90,bt-.05),(180,bt-.05)]
    R=[(262,303),(291,212),(236,245),(256,247),(217,246),(291,246),(291,290),(291,319),(249,364),(291,363),(291,378),(291,446),(212,428),(140,385),(128,305),(150,262),(86,240),(57,262),(9,378),(50,362),(291,4),(146,4),(9,4),(9,170),(291,496),(120,480),(9,500)]
    F_=MEAS or {(291,127):(0,E+.068),(240,132):(22,E+.066),(196,137):(44,E+.062),(236,203):(te,E+.021),(272,212):(te-12,E+.016),(199,220):(te+13,E+.014)}
    for k_,v_ in F_.items(): R.append(k_); S_.append((v_[0],v_[1]-(.005 if k_ in HL else 0)))
    k=np.array([1,1400.]); s=[(a,(b-E)*1400) for a,b in S_]; q=tps(s,R)(np.stack([th(V[:,0],V[:,1]),(V[:,2]-E)*1400],1)); return q.clip([2,2],[291,505])/np.array([293,520])
def hairmask(x,f,z,E):
    """height above the hairline; the front follows the line measured on the photo"""
    lim=np.interp(f,[-.12,-.02,.028,.036,.062,.068,.084,.094,.108,.125],[E-.066,E-.058,E-.026,E+.014,E+.014,E-.028,E-.022,E+.028,E+.056,E+.066])
    if MEAS:
        q=sorted(MEAS[k] for k in HL); a=[u for u,_ in q]; h=[v-.002 for _,v in q]; th=np.degrees(np.arctan2(np.abs(x),f-.045)); front=np.interp(th,a+[a[-1]+7,a[-1]+12],h+[E-.004,E-.028]); lim=np.where((f>.06)&(th<a[-1]+12),front,lim)
    return z-lim
HL=[(291,127),(196,137),(184,185),(165,215)]
def smooth(V,F,m,n,ed):
    e=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1),axis=0)
    for _ in range(n):
        a=np.zeros_like(V,dtype=float); c=np.zeros(len(V)); np.add.at(a,e[:,0],V[e[:,1]]); np.add.at(a,e[:,1],V[e[:,0]]); np.add.at(c,e.ravel(),1); ok=(c>0)&~ed; V=V.copy(); V[ok]=V[ok]*.5+.5*(a[ok]/c[ok,None])
    return V
def hair(d,E):
    V=d['V'].astype(float); b=d['g_body']&~d['g_ears']; f=-V[:,1]; sd=hairmask(V[:,0],f,V[:,2],E); m=b&(sd>-.004)&(V[:,2]>E-.07); F=d['F'][m[d['F']].all(1)]
    N=normals(V,d['F'][d['g_body'][d['F']].all(1)]); c=np.array([0,-.02,E+.03])
    if (N[m]*(V[m]-c)).sum(1).mean()<0: N=-N
    N=np.nan_to_num(N); e=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); u,cn=np.unique(e,axis=0,return_counts=True); ed=np.zeros(len(V),bool); ed[u[cn==1].ravel()]=True
    x=V[:,0]; z=V[:,2]; t=np.clip(sd/.03,0,1)**.6; up=np.clip((z-(E+.030))/.06,0,1); front=np.clip((f-.035)/.06,0,1); th=np.arctan2(x,f-.03); s_=x-.028
    cl=np.sin(th*11+z*60)*.5+np.sin(th*6-z*85+1.3)*.5                          # big loose clumps
    vol=.014+.013*up+.006*front*up*np.clip(-s_/.05,0,1)-.007*np.exp(-(s_/.013)**2)*up*front+.004*cl*up
    vol=np.where(ed,.003,vol*t+.003); q=V+N*vol[:,None]; q=smooth(q,F,m,2,ed)
    rim=ed&(sd<.03); dz=np.minimum(sd,.020)+np.where(f>.06,.0065+.0035*np.sin(th*23)*np.sin(th*9+1),.006); q[rim,2]-=dz[rim]
    fr=front*np.exp(-(np.maximum(sd,0)/.022)**2); q[:,1]-=fr*.007; q[:,0]-=fr*.004
    rho=np.hypot(x,f-.03); v_=np.where(rim,-.010,np.maximum(sd,0))+np.maximum(.10-rho,0); sw=front*np.where(x<.028,1.,-.6)
    return q,F,np.stack([th/np.pi*2.5+.5+sw*v_*4.5,.06+(v_+.010)/.30*.94],1)
def hairtex():
    """strands cut from the reference hair; lower edge breaks up into tips"""
    a=np.array(Image.open(f'{H}/skin/ref.webp').convert('RGB').crop((4,12,180,188)).resize((128,256),Image.BICUBIC),float); a=np.concatenate([a,a[:,::-1]],1)[::-1]; l=a.mean(2,keepdims=True); hi=l-np.array(Image.fromarray(l[...,0].astype('u1')).filter(ImageFilter.GaussianBlur(14)),float)[...,None]
    r=np.random.default_rng(7); st=np.array(Image.fromarray((r.random((1,128))*255).astype('u1')).resize((256,256),Image.BICUBIC),float)[...,None]/255-.5
    l=np.clip(25+hi*1.15+st*9,8,70); o=l*np.array([1.07,.94,.86]); y=np.arange(256)[:,None]/256; tip=np.interp(np.arange(256),np.linspace(0,256,110),r.uniform(0,1,110)**2*.055); al=np.clip((y-tip[None])/.030,0,1)*255; return np.dstack([o,al]).clip(0,255).astype('u1')
def locktex():
    r=np.random.default_rng(11); h,w=128,64; out=np.zeros((h,w*4,4),'u1'); y=np.linspace(0,1,h)[:,None]
    for k in range(4):
        n=np.array(Image.fromarray((r.random((2,24))*255).astype('u1')).resize((w,h),Image.BICUBIC),float)/255; x=np.linspace(-1,1,w)[None]; l=17+34*n*(.45+.55*np.sin(np.pi*np.clip(y*1.1+.1,0,1)))*(1-.45*np.abs(x))
        end=np.interp(np.arange(w),np.linspace(0,w,15),r.uniform(.70,1.0,15))*(1-.30*np.abs(x[0])**1.5); wd=1-.55*y**2-.05*np.sin(y*9+k); al=np.clip((end[None]-y)/.05,0,1)*np.clip((wd-np.abs(x))/.14,0,1)*np.clip(y/.10,0,1); out[:,k*w:(k+1)*w]=np.dstack([l*1.08,l*.94,l*.86,al*255]).clip(0,255)
    return out
def locks(d,E,hq,hf):
    """loose tufts laid over the cap: they give volume and an uneven outline"""
    r=np.random.default_rng(5); C=np.array([0,-.02,E+.030]); m=np.unique(hf); D=hq[m]-C; R=np.linalg.norm(D,axis=1); U=D/R[:,None]
    def rad(u): k=np.argsort(-(U@u))[:6]; w=1/(1.0005-U[k]@u); return (R[k]*w).sum()/w.sum()
    V=d['V'].astype(float); sdv=hairmask(V[:,0],-V[:,1],V[:,2],E); P=[];N=[];T=[];F=[]; crown=np.array([.014,.045,E+.10]); roots=[]
    for i in r.permutation(len(m)):
        v=m[i]; p=hq[v]; top=p[2]>E+.055; s=sdv[v]; gap=.0125 if top else .0155
        back=p[1]>.0 and p[2]>E-.045
        if s<(.006 if back else .012) or (p[2]<E and not back) or any(np.linalg.norm(p-q)<gap for q in roots): continue
        roots.append(p)
        u=U[i]; fr=np.clip((-p[1]-.0)/.08,0,1); hi=np.clip((p[2]-(E+.045))/.05,0,1)
        dr=(p-crown); dr/=np.linalg.norm(dr)+1e-9; dr=dr+np.array([-.75,-.25,0])*fr*hi+np.array([0,.35,-.5])*(1-hi)+r.normal(0,.20,3); dr-=u*(dr@u); dr/=np.linalg.norm(dr); side=np.cross(u,dr)
        L=(.050+.016*r.random())*(hi)+(.030+.008*r.random())*(1-hi); wd=.0115*hi+.0095*(1-hi); lift=(.0035+.0050*r.random())*hi+.0015*(1-hi)+.0030*fr*hi; bend=r.normal(0,.010)-.006*fr*hi; k=r.integers(4); i0=len(P)
        for j in range(5):
            t=j/4; q=p+dr*L*t+side*bend*t*t; w=q-C; un=w/np.linalg.norm(w); ra=rad(un)+.0012+lift*np.sin(np.pi*min(t*.62+.12,1)); c=C+un*ra
            for g in(-1,1): P.append(c+side*g*wd*(1-.25*t)); N.append(un+side*g*.35); T.append(((k+(g+1)/2*.94+.03)/4,min(t*.97+.015,.985)))
        for j in range(4): a=i0+2*j; F+=[[a,a+1,a+3],[a,a+3,a+2]]
    N=np.array(N); N/=np.linalg.norm(N,axis=1,keepdims=True); print('locks',len(roots),'verts',len(P)); return (np.array(P)*[1,-1,1],N*[1,-1,1],np.array(T),np.array(F),locktex())
GL=dict(cx=.0335,w=.056,top=.010,h=.032,fo=.030,wrap=.012,tp=.004)
def lenspath(g,e,E,s,n=5,rad=.007):
    """rounded rectangular lens outline, inner edge first"""
    hw=g['w']/2; a=[]; c=[(-hw,0,180),(hw,0,90),(hw-g['tp'],-g['h'],0),(-hw+g['tp'],-g['h'],-90)]
    for i,(u,v,an) in enumerate(c):
        rr=rad*(.55 if i<2 else 1.25); ox=u+(rr if u<0 else -rr); oy=v-rr if v==0 else v+rr
        for k in np.linspace(0,1,n): t=np.radians(an-90*k); a.append((ox+rr*np.cos(t),oy+rr*np.sin(t)))
    a=np.array(a); x=g['cx']+a[:,0]; return np.stack([s*x,-(-e[1]+g['fo']-(x/.06)**2*g['wrap']),E+g['top']+a[:,1]],1)
def glasses(d,E):
    g=GL; e=d['V'][d['g_joint-l-eye']].mean(0); P=[];F=[]
    def tube(pts,hs,depth,closed,flat):
        pts=np.array(pts,float); n=len(pts); i0=len(P)
        for i in range(n):
            a=pts[(i-1)%n] if closed or i>0 else pts[i]; b=pts[(i+1)%n] if closed or i<n-1 else pts[i]; t=(b-a)/np.linalg.norm(b-a); s=np.cross(t,flat); s/=np.linalg.norm(s); w=hs[i]/2
            for k,l in((-1,-1),(1,-1),(1,1),(-1,1)): P.append(pts[i]+s*k*w+flat*l*depth/2)
        for i in range(n if closed else n-1):
            j=(i+1)%n
            for k in range(4): a,b=i0+i*4+k,i0+i*4+(k+1)%4; c_,d_=i0+j*4+k,i0+j*4+(k+1)%4; F.extend([[a,b,d_],[a,d_,c_]])
        if not closed: F.extend([[i0,i0+1,i0+2],[i0,i0+2,i0+3],[i0+n*4-4,i0+n*4-3,i0+n*4-2],[i0+n*4-4,i0+n*4-2,i0+n*4-1]])
    L=[]; ears=d['V'][d['g_ears']]; face=np.array([0,-1.,0]); zt=E+g['top']
    for s in(1,-1):
        c=lenspath(g,e,E,s); hs=np.interp(c[:,2],[zt-g['h'],zt-.012,zt-.002],[.0017,.0022,.0034]); tube(c,hs,.0035,True,face); L.append(c)
        er=ears[ears[:,0]*s>0]; ex=np.abs(er[:,0]).min()+.004; ey=er[er[:,2]>np.percentile(er[:,2],80)][:,1].min(); ez=min(er[:,2].max()-.004,E+.014); o=c[np.argmax(np.abs(c[:,0])-np.abs(c[:,2]-zt+.004))]
        hx=abs(o[0])+.0045; tube([(o[0],o[1],zt-.005),(s*hx,o[1]+.004,zt-.005),(s*(hx+.001),o[1]+.014,zt-.005),(s*(ex+.001),ey+.004,ez),(s*(ex-.001),ey+.022,ez-.004)],[.0050,.0050,.0044,.0038,.0032],.0024,False,np.array([s*1.,0,0]) if False else np.array([s*.5,-.5,0])/np.hypot(.5,.5))
    i=g['cx']-g['w']/2; f0=-e[1]+g['fo']+.0015; tube([(-i-.001,-f0,zt-.0065),(0,-f0-.001,zt-.0045),(i+.001,-f0,zt-.0065)],[.0032]*3,.0035,False,face); return np.array(P,'f4'),np.array(F),L
def parts(d,detail=True):
    lm=landmarks(d); E=lm['eye']; fl=clay.flat; ref=refhalf(); rt=np.dstack([ref,np.full(ref.shape[:2],255.)]).astype('u1'); V=d['V']; uv=np.zeros((len(V),2)); b=d['g_body']&(V[:,2]>1.40); uv[b]=headuv(d,V[b],lm); dk=np.load(f'{H}/bl/marks.npz')['dark']; uv[dk]=np.where((V[dk,2]>lm['base']-.004)[:,None],[[286,333]],[[280,363]])/np.array([293,520])
    dd=dict(d); out=[clay.hpart(d,b,rt,uv)]
    for s in'lr':
        g=d[f'g_helper-{s}-eye']; c=d['V'][d[f'g_joint-{s}-eye']].mean(0); p=V[g]; r=np.abs(p-c).max(); q=np.zeros((len(V),2)); q[g]=np.clip(.5+(p[:,[0,2]]-c[[0,2]])/r/2.0,0,1)
        n=64; yy,xx=np.mgrid[0:n,0:n]; R=np.hypot(xx-31.5,yy-31.5)/32; t=np.zeros((n,n,4),'u1'); t[...,3]=255; t[...,:3]=(205,198,190); t[R<.46,:3]=(62,40,26); t[R<.20,:3]=(10,8,8); out.append(clay.hpart(d,g,t,q))
    mk=lambda P,F,U,T:(lambda N:(P*[1,-1,1],N*[1,-1,1],U,F,T))(np.nan_to_num(normals(P,F)))
    hq,hf,hu=hair(d,E); hp=mk(hq,hf,hu,hairtex()); m=np.unique(hf); 
    if (hp[1][m]*(hp[0][m]-hp[0][m].mean(0))).sum(1).mean()<0: hp=(hp[0],-hp[1],*hp[2:])
    out.append(hp); lk=locks(d,E,hq,hf); out.append(lk); P,F,L=glasses(d,E); gp=mk(P,F,np.zeros((len(P),2)),fl((22,22,26))); out.append((gp[0],gp[1]*0+[0,.6,.8],*gp[2:]))
    for c in L: out.append(((np.array(c)*[1,-1,1]),np.tile([0,.6,.8],(len(c),1)),np.zeros((len(c),2)),np.array([[0,i,i+1] for i in range(1,len(c)-1)]),np.full((2,2,4),(190,205,230,22),'u1')))
    return out,lm
if __name__=='__main__':
    d=clay.load(); p,lm=parts(d); print({k:round(float(v-lm['eye']),4) for k,v in lm.items()}); E=lm['eye']; c=np.array([0,.085,E-.012]); s=1180
    a=sheet(p,[(0,c,s),(35,c,s),(90,c,s),(-35,c,s)],(400,460),None,None,None); q=[clay.hpart(d,d['g_body'],clay.flat((196,150,122))),clay.hpart(d,d['g_helper-l-eye']|d['g_helper-r-eye'],clay.flat((235,235,235)))]
    b=sheet(q,[(0,c,s),(35,c,s),(90,c,s)],(400,460),None,None,None); ph=Image.open('MASAUSTU/topal/'+[f for f in os.listdir('MASAUSTU/topal') if f.startswith('Ekran')][0]).convert('RGB').rotate(11,center=(470,290),resample=Image.BICUBIC).crop((290,70,650,484)).resize((400,460)); ph=Image.eval(ph,lambda v:min(255,int(v*1.5)))
    o=Image.new('RGB',(1600,920)); o.paste(a,(0,0)); o.paste(b,(0,460)); o.paste(ph,(1200,460)); o.save(f'{H}/skin/head2.png')
