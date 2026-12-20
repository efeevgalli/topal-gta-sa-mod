import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scene import *
from PIL import ImageDraw,ImageFilter
K=f'{H}/skin'; TONE=np.array([178,128,96.])
def tps(src,dst):
    s=np.array(src,float); d=np.array(dst,float); n=len(s)
    U=lambda r2: np.where(r2>0,r2*np.log(np.maximum(r2,1e-12)),0)
    A=np.zeros((n+3,n+3)); A[:n,:n]=U(((s[:,None]-s[None])**2).sum(-1))+np.eye(n)*2; A[:n,n]=1; A[:n,n+1:]=s; A[n,:n]=1; A[n+1:,:n]=s.T
    w=np.linalg.solve(A,np.vstack([d,np.zeros((3,2))]))
    return lambda p:(U(((p[:,None]-s[None])**2).sum(-1))@w[:n]+w[n]+p@w[n+1:])
def samp(a,x,y):
    h,w=a.shape[:2]; x=np.clip(x,0,w-1.001); y=np.clip(y,0,h-1.001); i=x.astype(int); j=y.astype(int); f=(x-i)[...,None]; g=(y-j)[...,None]
    return (a[j,i]*(1-f)+a[j,i+1]*f)*(1-g)+(a[j+1,i]*(1-f)+a[j+1,i+1]*f)*g
def inpaint(a,m,it=600):
    a=a.copy(); a[m]=a[~m].mean(0)
    ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min()-2,ys.max()+3,xs.min()-2,xs.max()+3; s=a[y0:y1,x0:x1]; q=m[y0:y1,x0:x1]
    for _ in range(it):
        p=np.pad(s,((1,1),(1,1),(0,0)),'edge'); s[q]=((p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/4)[q]
    return a
def blurmask(im,r): return np.array(im.filter(ImageFilter.GaussianBlur(r)),float)[...,None]/255
# ---------- face ----------
def face():
    ref=np.array(Image.open(f'{K}/ref.webp').convert('RGB').crop((0,0,585,520)),float)
    ref=ref[:, :293]                                   # half face, centre at x=291
    m=Image.new('L',(293,520)); d=ImageDraw.Draw(m)    # painted glasses frame
    d.line([(138,244),(176,234),(196,226)],fill=255,width=24)
    d.line([(192,226),(277,226)],fill=255,width=9); d.line([(193,224),(199,264)],fill=255,width=11); d.line([(199,266),(268,266)],fill=255,width=10); d.line([(268,266),(279,228)],fill=255,width=11); d.line([(274,232),(293,232)],fill=255,width=14)
    lens=Image.new('L',(293,520)); ImageDraw.Draw(lens).polygon([(196,227),(276,227),(267,265),(200,264)],fill=255)
    L=blurmask(lens,1.5); ref=ref*(1+.30*L); ref=inpaint(ref,np.array(m)>0)
    cj=np.array(tex('player_face').convert('RGB'),float)
    C=[(0,0),(64,0),(127.5,0),(0,40),(40,20),(127.5,17),(106,17),(89,19),(80,40),(77,52),(127.5,46),(118,47),(108,44),(98,48),(101.5,56.5),(107.5,56.5),(114,57),(127.5,56),(127.5,66),(122.5,72.5),(117.3,71),(127.5,75),(127.5,83.5),(114.5,87),(127.5,87),(127.5,92.5),(127.5,108),(127.5,122),(95,108),(72,90),(66,72),(58,44),(47,54),(65,52),(0,79),(35,78),(0,127),(60,110)]
    R=[(9,4),(146,4),(291,4),(9,170),(95,80),(291,126),(240,132),(196,137),(163,215),(150,262),(291,212),(272,214),(238,206),(198,220),(217,246),(236,245),(256,247),(291,246),(291,292),(276,312),(262,306),(291,319),(291,349),(249,364),(291,363),(291,378),(291,446),(291,500),(212,428),(140,385),(128,310),(86,240),(57,262),(119,262),(9,378),(50,362),(9,510),(120,470)]
    f=tps(C,R); n=256; yy,xx=np.mgrid[0:n,0:n]; P=np.stack([(xx.ravel()+.5)/2,(yy.ravel()+.5)/2],1); q=f(P)
    rb=np.array(Image.fromarray(ref.clip(0,255).astype('u1')).filter(ImageFilter.GaussianBlur(.7)),float)
    out=samp(rb,q[:,0].reshape(n,n),q[:,1].reshape(n,n))
    ck=out[126:150,170:190].reshape(-1,3); cheek=np.median(ck,0); gain=TONE/cheek; print('cheek',cheek.round(),'gain',gain.round(2))
    out=out*gain; lum=out.mean(2,keepdims=True); out=np.where(lum<60,out*.0+lum*np.array([1.0,.93,.88]),out) # keep hair neutral-dark
    lm=out.mean(2,keepdims=True); hi=TONE.mean()*1.12; out=np.where(lm>hi,out*((hi+(lm-hi)*.35)/np.maximum(lm,1)),out)
    big=lambda im: np.array(im.resize((n,n),Image.BICUBIC),float)
    cb=big(Image.fromarray(cj.astype('u1'))); cl=cb.mean(2,keepdims=True)
    def put(mask,col):
        nonlocal out; out=out*(1-mask)+col*mask
    def M(fn,r):
        k=Image.new('L',(n,n)); fn(ImageDraw.Draw(k)); return blurmask(k,r)
    skin=TONE*(cl/np.median(cl[126:150,170:190]))**.75
    put(M(lambda d:d.ellipse((196,104,233,123),fill=255),2.5),skin)                       # eyelids from the game, recoloured
    put(M(lambda d:d.polygon([(95,108),(104,92),(114,88),(126,92),(132,110),(134,150),(120,176),(96,176),(86,150)],fill=255),3),TONE*.97) # no ear painted under the 3D ear
    nk=M(lambda d:d.polygon([(0,168),(60,168),(110,172),(134,178),(150,200),(190,222),(256,246),(256,256),(0,256)],fill=255),5); put(nk,TONE*.93)
    # ear, from reference ear tile
    ear=np.array(Image.open(f'{K}/ref.webp').convert('RGB').crop((499,428,566,515)).resize((48,72),Image.LANCZOS),float)*gain
    el=ear.mean(2,keepdims=True); sat=ear.max(2,keepdims=True)-ear.min(2,keepdims=True); ear=np.where((el<50)|(sat<38),TONE*.86,ear)
    out[180:252,0:48]=ear; 
    for (a,b,c,e) in [(46,200,90,232),(44,236,142,256),(66,162,102,184)]: out[b:e,a:c]=cb[b:e,a:c]  # eyeball, teeth, gums
    ey=np.zeros((n,n,1)); ey[200:232,46:90]=1
    bl=(cl<75)&(ey>0); out=np.where(bl,cl*np.array([1.05,.78,.6]),out)                     # brown iris
    im=Image.fromarray(out.clip(0,255).astype('u1')); im=im.resize((128,128),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.8,45,0)); return im
# ---------- skin of body ----------
def recolor_skin(im,ref_l,p=.8):
    a=np.array(im.convert('RGB'),float); l=a.mean(2,keepdims=True); o=TONE*.96*(np.maximum(l,1)/ref_l)**p
    k=np.clip(l/22,0,1); return Image.fromarray((o*k).clip(0,255).astype('u1'))
def torso(im): return recolor_skin(im,62)
def legs(im):
    a=np.array(im.convert('RGB'),float); sat=a.max(2)-a.min(2); s=np.array(recolor_skin(im,52),float); m=np.clip((sat-14)/12,0,1)[...,None]
    return Image.fromarray((s*m+a*(1-m)).clip(0,255).astype('u1'))
# ---------- shirt ----------
def dog():
    im=Image.open('MASAUSTU/topal/logo.jpg').convert('RGB'); k=Image.new('L',im.size)
    ImageDraw.Draw(k).polygon([(430,4),(340,28),(272,42),(222,86),(196,130),(184,200),(168,290),(170,380),(176,440),(130,505),(92,575),(80,620),(92,662),(150,692),(185,728),(240,746),(310,738),(372,745),(390,702),(560,728),(720,715),(800,680),(830,636),(822,540),(808,400),(790,320),(745,205),(690,125),(610,52),(520,12)],fill=255)
    im=im.filter(ImageFilter.UnsharpMask(6,80,0)); im=Image.eval(im,lambda v:int(max(0,min(255,(v-120)*1.18+128)))); im.putalpha(k.filter(ImageFilter.GaussianBlur(2))); return im.crop(k.getbbox())
def word(h):
    f=tex('fonts','font1').getchannel('A'); w0=f.width//16; h0=f.width*40/512
    gl=[]
    for r,c in((10,14),(10,9),(10,10),(9,11),(10,6)):
        g=f.crop((c*w0,int(r*h0),(c+1)*w0,int((r+1)*h0))).resize((w0*8,int(h0*8)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)).point(lambda v:max(0,min(255,(v-110)*10))); b=g.getbbox(); gl.append(g.crop((b[0],0,b[2],g.height)))
    gap=w0//2; W=sum(g.width for g in gl)+gap*4; o=Image.new('L',(W,gl[0].height)); x=0
    for g in gl: o.paste(g,(x,0)); x+=g.width+gap
    o=o.crop(o.getbbox()); return o.resize((int(o.width*h/o.height),h),Image.LANCZOS)
def neon(mask_im,col,glow,pad=40):
    """coloured art with dark edge and glow; mask_im L, col RGBA same size"""
    w,h=mask_im.width+2*pad,mask_im.height+2*pad; m=Image.new('L',(w,h)); m.paste(mask_im,(pad,pad)); c=Image.new('RGBA',(w,h)); c.paste(col,(pad,pad))
    o=Image.new('RGBA',(w,h)); g=Image.composite(glow.resize((w,h)),Image.new('RGBA',(w,h)),Image.new('L',(w,h),255))
    gl=m.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(6)); g.putalpha(gl.point(lambda v:int(v*.75))); o=Image.alpha_composite(o,g)
    e=Image.new('RGBA',(w,h),(12,8,24,255)); e.putalpha(m.filter(ImageFilter.MaxFilter(9))); o=Image.alpha_composite(o,e); c.putalpha(m); return Image.alpha_composite(o,c)
def grad(w,h,a=(60,200,235),b=(176,40,214)):
    t=np.linspace(0,1,w)[None,:,None]; x=np.broadcast_to(np.array(a)*(1-t)+np.array(b)*t,(h,w,3)); return Image.fromarray(x.astype('u1')).convert('RGBA')
def shirt():
    src=tex('tshirtwhite'); a=np.array(src,float); l=a[...,:3].mean(2,keepdims=True); base=np.array([47,34,74.])*(l/215)**1.9
    im=Image.fromarray(np.concatenate([base.clip(0,255),a[...,3:]],2).astype('u1')); S4=1024; big=im.resize((S4,S4),Image.LANCZOS); art=Image.new('RGBA',(S4,S4))
    d=dog(); d=d.resize((262,int(d.height*262/d.width)),Image.LANCZOS); n=neon(d.getchannel('A'),d,grad(10,10)); art.alpha_composite(n,(FC[0]*4-n.width//2,FC[1]*4-n.height//2))
    w=word(104); w=w.resize((284,int(w.height*1.25)),Image.LANCZOS); n=neon(w,grad(*w.size),grad(10,10)); art.alpha_composite(n,(BC[0]*4-n.width//2,BC[1]*4-n.height//2))
    s=np.array(art.resize((256,256),Image.LANCZOS),float); b=np.array(im,float); al=s[...,3:]/255; sh=(.55+.45*l/230); b[...,:3]=b[...,:3]*(1-al)+s[...,:3]*sh*al
    return Image.fromarray(b.clip(0,255).astype('u1'))
def jeans():
    a=np.array(tex('jeansdenim').convert('RGB'),float); l=a.mean(2,keepdims=True); o=np.array([40,46,78.])*(l/72)**.95
    o[:26]=a[:26]*.0+o[:26]*.75; t=np.arange(128)[None,:,None]; s=np.exp(-((t-64)/1.5)**4); s=np.repeat(s,256,0); s[:26]=0; o=o*(1-s)+np.array([150,62,205.])*(l/80).clip(.5,1.3)*s
    return Image.fromarray(o.clip(0,255).astype('u1'))
def shoes():
    a=np.array(tex('sneakerprowht').convert('RGB'),float); l=a.mean(2,keepdims=True); blue=np.clip((a[...,2:]-a[...,:1]-8)/18,0,1)*(l<120); sole=np.zeros_like(l); sole[:32,17:]=1; k=blue*(1-sole)
    return Image.fromarray((a*(1-k)+np.array([40,190,215.])*(.65+l/160)*k).clip(0,255).astype('u1'))
def specs():
    n=8; im=Image.new('RGBA',(64*n,32*n),(14,14,18,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((2*n,6*n,54*n,27*n),radius=4*n,fill=(150,175,205,22)); d.polygon([(14*n,8*n),(19*n,8*n),(11*n,25*n),(6*n,25*n)],fill=(225,235,255,40))
    d.rounded_rectangle((2*n,6*n,54*n,27*n),radius=4*n,outline=(14,14,18,255),width=int(2.4*n)); d.rectangle((2*n,6*n,54*n,int(9.2*n)),fill=(14,14,18,255)); d.rectangle((53*n,8*n,64*n,11*n),fill=(14,14,18,255)); d.rectangle((0,9*n,5*n,14*n),fill=(14,14,18,255))
    return im.resize((64,32),Image.LANCZOS)
# ---------- head shape ----------
hairmap=None
def shape(g,cjface):
    V=g['V'].copy(); uv=g['uv']; y=V[:,1]; ay=np.abs(y); z=V[:,2]; x=V[:,0]; G=lambda v,c,s:np.exp(-((v-c)/s)**2)
    px=uv*128; atlas=(px[:,1]>=90)&(px[:,0]<62)|((px[:,0]>33)&(px[:,0]<52)&(px[:,1]>80)&(px[:,1]<93))   # ear/eye/teeth/gums
    f=~atlas; N=normals(V,g['tri']); key=np.round(g['V'],4); _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); A=np.zeros((inv.max()+1,3)); np.add.at(A,inv,N); N=A[inv]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    if (N*(V-np.array([.03,0,.67]))).sum(1).mean()<0: N=-N
    D=np.zeros_like(V); front=np.clip((x-.085)/.025,0,1)*f
    nose=G(z,.648,.022)*np.clip((.032-ay)/.012,0,1)*front; D[:,1]-=y*.26*nose; D[:,0]+=.003*G(z,.668,.014)*G(ay,0,.012)*front
    mouth=f|(px[:,1]>=117); lips=G(z,.606,.016)*G(ay,0,.034)*np.clip((x-.085)/.025,0,1)*mouth; D[:,0]-=.0055*lips+.002*lips*(px[:,1]>=117)
    D[:,0]-=.0045*G(z,.700,.013)*G(ay,.02,.035)*front
    D[:,0]+=.004*G(z,.568,.014)*G(ay,0,.03)*front; D[:,2]-=.004*G(z,.562,.014)*G(ay,0,.05)*np.clip((x-.05)/.04,0,1)*f
    D[:,1]-=y*.05*G(z,.60,.03)*np.clip(x/.05,0,1)*f
    ix=np.clip(px.astype(int),0,127); hl=np.array(cjface.convert('L').filter(ImageFilter.GaussianBlur(2)),float)[ix[:,1],ix[:,0]]
    hair=np.clip((46-hl)/14,0,1)*f*(px[:,1]<74)*((px[:,0]<92)|(px[:,1]<20)); up=np.clip((z-.69)/.06,0,1)
    D+=N*(hair*(.005+.008*up))[:,None]; D[:,2]+=hair*up*(.011+.008*np.clip((x-.0)/.08,0,1)); 
    return V+D.astype('f4')
def body_tex(): return over(torso(tex('player_torso','torso')),shirt())
g=geo('tshirt',2); Y0=np.abs(g['V'][:,1])<.02; fr=Y0&(g['V'][:,0]>.05); bk=Y0&(g['V'][:,0]<0)
FC=(int(round(np.median(g['uv'][fr,0])*256)),0); BC=(int(round(np.median(g['uv'][bk,0])*256)),0)
zc=lambda m,zv:int(round(np.interp(zv,*(lambda q:(q[0],q[1]))(np.array(sorted(zip(g['V'][m,2],g['uv'][m,1]))).T))*256)); FC=(FC[0],zc(fr,.265)); BC=(BC[0],zc(bk,.27))
if __name__=='__main__':
    print('front',FC,'back',BC); T=dict(face=face(),shirt=shirt(),jeans=jeans(),shoes=shoes(),specs=specs(),torso=torso(tex('player_torso','torso')),legs=legs(tex('player_legs','legs')))
    for k,v in T.items(): v.save(f'{K}/out/{k}.png')
    c0=tex('player_face'); hg=geo('head'); hv=shape(hg,c0); sp=geo('glasses01')
    body=over(T['torso'],T['shirt']); lg=over(T['legs'],T['jeans'])
    p=[part(hg,T['face'],hv),part(geo('tshirt'),body),part(geo('hands'),body),part(geo('jeans'),lg),part(geo('sneaker'),T['shoes']),part(sp,T['specs'])]
    hc=(0,.04,.675); bc=(0,.02,-.12)
    a=sheet(p,[(0,bc,400),(35,bc,400),(90,bc,400),(180,bc,400)],(410,800),None,None,None); b=sheet(p,[(0,hc,1400),(35,hc,1400),(90,hc,1400),(180,hc,1400)],(410,430),None,None,None)
    im=Image.new('RGB',(1640,1230)); im.paste(b,(0,0)); im.paste(a,(0,430)); im.save(f'{K}/v2.png')
    def ped(n):
        b=open(f'{O}/{n}.dff','rb').read(); g=geos(b)[0][0]; t=tex(n); return [part(g,t)]
    c=[cj(),p]
    try: c+=[ped('sweet'),ped('ryder')]
    except Exception as e: print('ped error',repr(e))
    out=Image.new('RGB',(400*len(c),1000))
    for i,q in enumerate(c):
        allv=np.concatenate([x[0] for x in q]); top=allv[:,2].max(); hh=np.array([0,.04,top-.125])
        out.paste(sheet(q,[(20,hh,1250)],(400,400),None,None,None),(400*i,0)); out.paste(sheet(q,[(20,np.array([0,.02,top-.93]),300)],(400,600),None,None,None),(400*i,400))
    out.save(f'{K}/v2_compare.png')
    ts=Image.new('RGB',(1500,512),(60,60,80)); xo=0
    for k,s in(('face',512),('shirt',512),('jeans',256),('shoes',200)):
        i=T[k].convert('RGBA'); r=s/i.width; i=i.resize((s,int(i.height*r)),Image.NEAREST); ts.paste(i,(xo,0),i); xo+=s+4
    sp2=T['specs'].resize((200,100),Image.NEAREST); ts.paste(sp2,(1288,220),sp2); ts.save(f'{K}/v2_tex.png')
