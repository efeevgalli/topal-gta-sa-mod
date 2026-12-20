# -*- coding: utf-8 -*-
"""clothes painter: recolours, patterns that follow the body in 3D, prints projected on chest / back / sleeves"""
import os,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont,ImageFilter
from maps import maps
FD='C:/Windows/Fonts/'; F=dict(I='impact.ttf',B='ariblk.ttf',D='arialbd.ttf',R='ROCKEB.TTF',C='COOPBL.TTF',S='BRUSHSCI.TTF',V='GILSANUB.TTF',O='OLDENGL.TTF',X='STENCIL.TTF',Y='georgiab.ttf',L='BRLNSB.TTF',E='ELEPHNT.TTF',T='timesbd.ttf')
W=(242,240,234); K=(18,16,20); GOLD=(226,178,64); PUR=(104,40,150)
# ---- prints
def txt(s,f='I',c=W,st=None,sw=0,h=160,arc=0,sp=0):
    ft=ImageFont.truetype(FD+F[f],h); wd=[ft.getlength(ch)+sp for ch in s]; kern=[ft.getlength(s[:i+1])-ft.getlength(s[:i]) for i in range(len(s))]; wd=[k+sp for k in kern]; tw=int(sum(wd)); p=h//2+sw*2; im=Image.new('RGBA',(tw+2*p,int(h*1.5)+2*p+abs(int(arc*tw))),(0,0,0,0))
    if not arc: ImageDraw.Draw(im); x=p
    x=p
    for ch,w in zip(s,wd):
        t=((x+w/2-p)/tw*2-1); dy=arc*tw*t*t if arc>0 else arc*tw*(t*t-1); g=Image.new('RGBA',(int(w)+2*p,im.height),(0,0,0,0)); ImageDraw.Draw(g).text((p,p),ch,font=ft,fill=c+(255,),stroke_width=sw,stroke_fill=(st or c)+(255,))
        if arc: g=g.rotate(-np.degrees(np.arctan(4*arc*t))*.9,Image.BICUBIC,center=(p+w/2,p+h/2))
        im.alpha_composite(g,(max(0,int(x-p)),max(0,int(dy)))); x+=w
    return im.crop(im.getbbox())
def stack(L,gap=.08,wd=600):
    """prints under each other; each is (picture, width 0..1)"""
    P=[i.resize((max(1,int(wd*w)),max(1,int(i.height*wd*w/i.width))),Image.LANCZOS) for i,w in L]; g=int(gap*wd); o=Image.new('RGBA',(wd,sum(p.height for p in P)+g*(len(P)-1)),(0,0,0,0)); y=0
    for p in P: o.alpha_composite(p,((wd-p.width)//2,y)); y+=p.height+g
    return o
def icon(k,c=W,c2=K,n=400):
    S=2; N=n*S; im=Image.new('RGBA',(N,N),(0,0,0,0)); d=ImageDraw.Draw(im); q=lambda L:[(x*N/100,y*N/100) for x,y in L]; C=c+(255,); B=c2+(255,); e=lambda x0,y0,x1,y1,f:d.ellipse([v*N/100 for v in(x0,y0,x1,y1)],fill=f); r=lambda x0,y0,x1,y1,f,rr=0:d.rounded_rectangle([v*N/100 for v in(x0,y0,x1,y1)],rr*N/100,fill=f)
    hexa=lambda cx,cy,R:[(cx+R*np.cos(np.pi/6+i*np.pi/3),cy+R*np.sin(np.pi/6+i*np.pi/3)) for i in range(6)]
    if k=='bee':
        d.polygon(q(hexa(50,50,49)),fill=B); d.polygon(q(hexa(50,50,44)),fill=C); d.polygon(q(hexa(50,50,40)),fill=B)
        w=Image.new('RGBA',(N,N),(0,0,0,0)); dw=ImageDraw.Draw(w); dw.ellipse([.14*N,.30*N,.50*N,.50*N],fill=(236,232,244,255)); w=w.rotate(-24,center=(.5*N,.45*N)); im.alpha_composite(w); im.alpha_composite(w.transpose(Image.FLIP_LEFT_RIGHT)); d=ImageDraw.Draw(im)
        d.ellipse([.385*N,.34*N,.615*N,.80*N],fill=C); [d.rectangle([.385*N,y*N,.615*N,(y+.055)*N],fill=B) for y in(.47,.585,.695)]; d.ellipse([.41*N,.24*N,.59*N,.42*N],fill=C); [d.line([(.5+s*.03)*N,.26*N,(.5+s*.1)*N,.17*N],fill=C,width=N//50) for s in(-1,1)]; d.polygon(q([(47,78),(53,78),(50,88)]),fill=C)
    elif k=='train':
        r(22,12,78,78,C,12); r(29,24,71,48,B,4); r(48,24,52,48,C); e(28,56,40,68,B); e(60,56,72,68,B); r(44,58,56,66,B,2); r(36,4,64,14,C,3); d.polygon(q([(30,80),(38,80),(22,98),(12,98)]),fill=C); d.polygon(q([(70,80),(62,80),(78,98),(88,98)]),fill=C); r(26,86,74,90,C)
    elif k=='swap':
        e(2,2,98,98,C); e(8,8,92,92,B); d.polygon(q([(22,40),(60,40),(60,26),(82,46),(60,66) if 0 else (60,52),(22,52)]),fill=C); d.polygon(q([(78,74),(40,74),(40,86) if 0 else (40,86),(18,68),(40,50) if 0 else (40,62),(78,62)]),fill=C); d.polygon(q([(60,24),(84,46),(60,56)]),fill=C); d.polygon(q([(40,90),(16,68),(40,58)]),fill=C)
    elif k=='mus':
        for s in(1,-1):
            L=[(50,42),(58,36),(68,38),(78,50),(88,54),(98,44),(96,60),(84,68),(70,66),(58,60),(50,54)]; L=[(50+s*(x-50),y) for x,y in L]; d.polygon(q(L),fill=C); d.ellipse([(50+min(s*3,s*31))*N/100,.36*N,(50+max(s*3,s*31))*N/100,.64*N],fill=C)
    elif k=='anchor':
        e(38,2,62,26,C); e(44,8,56,20,(0,0,0,0)); r(46,24,54,90,C); r(28,30,72,38,C,3); d.arc([.12*N,.30*N,.88*N,.96*N],20,160,fill=C,width=int(.085*N)); d.polygon(q([(6,62),(26,56),(20,78)]),fill=C); d.polygon(q([(94,62),(74,56),(80,78)]),fill=C)
    elif k=='crest':
        L=[(50,1),(90,12),(90,52),(50,99),(10,52),(10,12)]; d.polygon(q(L),fill=C); d.polygon(q([(50+(x-50)*.86,48+(y-48)*.86) for x,y in L]),fill=B); d.polygon(q([(50+(x-50)*.78,48+(y-48)*.78) for x,y in L]),outline=C,width=N//90)
        t=txt('T','O',c,h=300); t=t.resize((int(.5*N*t.width/t.height),int(.5*N)),Image.LANCZOS); im.alpha_composite(t,((N-t.width)//2,int(.2*N)))
    elif k=='star':
        L=[];
        for i in range(14): R=48 if i%2==0 else 30; a=-np.pi/2+i*np.pi/7; L.append((50+R*np.cos(a),50+R*np.sin(a)))
        d.polygon(q(L),fill=C); e(24,24,76,76,B); e(27,27,73,73,C); e(30,30,70,70,B); t=txt('T','R',c,h=300); t=t.resize((int(.28*N*t.width/t.height),int(.28*N)),Image.LANCZOS); im.alpha_composite(t,((N-t.width)//2,int(.36*N)))
    elif k=='cloud':
        L=((20,60,15),(38,46,20),(60,42,23),(80,58,17),(50,62,16))
        for g,f in((4,B),(0,C)):
            for x,y,R in L: e(x-R-g,y-R-g,x+R+g,y+R+g,f)
            r(18-g,58-g,82+g,76+g,f,8)
        d.arc([.48*N,.36*N,.72*N,.60*N],180,60,fill=B,width=N//34); d.arc([.28*N,.42*N,.46*N,.60*N],170,40,fill=B,width=N//34)
    elif k=='skull':
        e(18,8,82,70,C); r(34,56,66,84,C,4); e(28,34,46,54,B); e(54,34,72,54,B); d.polygon(q([(50,54),(45,64),(55,64)]),fill=B); [r(x,70,x+2,84,B) for x in(41,49,57)]
    return im.resize((n,n),Image.LANCZOS)
def badge(t,sub='',bg=(28,36,70),c=W,f='I',w=600,h=200,br=None):
    """a sewn cloth name plate"""
    o=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(o); d.rounded_rectangle([0,0,w-1,h-1],h//9,fill=bg+(255,));
    if br: d.rounded_rectangle([h//20,h//20,w-1-h//20,h-1-h//20],h//11,outline=br+(255,),width=max(3,h//28))
    P=[txt(t,f,c)]; P+= [txt(sub,'D',c)] if sub else []; H=[h*.56,h*.16] if sub else [h*.64]; y=h*.12 if sub else h*.18
    for p,z in zip(P,H): k=min(z/p.height,w*.88/p.width) if p is P[0] else z/p.height; p=p.resize((int(p.width*(w*.88/p.width if p is P[0] and 0 else k)),int(p.height*k)),Image.LANCZOS); o.alpha_composite(p,((w-p.width)//2,int(y+(z-p.height)/2))); y+=z+h*.07
    return o
# ---- painter
class Ped:
    def __init__(s,m,sharp=.7):
        s.m=m; s.q=maps(m); s.w,s.h=s.q['w'],s.q['h']; s.n=s.q['name']; o=Image.open(f'orig/{m}__{s.n}.png').convert('RGB'); s.o=np.array(o.resize((s.w,s.h),Image.LANCZOS)).astype('f4'); b=cv2.GaussianBlur(s.o,(0,0),3); s.o=(s.o+sharp*(s.o-b)).clip(0,255); s.a=s.o.copy()
        s.lum=s.o@np.array([.3,.59,.11],'f4'); s.x,s.y,s.z=[s.q['pos'][...,i] for i in range(3)]; s.nx,s.ny,s.nz=[s.q['nr'][...,i] for i in range(3)]; s.c=np.where(np.abs(s.ny)>=np.abs(s.nx)*.8,s.x,s.y+.11); s.rng=np.random.default_rng(sum(map(ord,m)))
        s.sat=(s.o.max(2)-s.o.min(2)); s.wr=(s.o[...,0]-s.o[...,2])/(s.o.max(2)+12); s.weave=cv2.GaussianBlur(s.rng.normal(0,1,(s.h,s.w)).astype('f4'),(0,0),.8); s.base=s.lum.copy()
    def r(s,*R,f=None,soft=1.2):
        """mask: boxes in a 256 x 512 picture, f = extra test"""
        M=np.zeros((s.h,s.w),'f4')
        for x0,y0,x1,y1 in R: M[int(y0*s.h/512):int(np.ceil(y1*s.h/512)),int(x0*s.w/256):int(np.ceil(x1*s.w/256))]=1
        if f is not None: M*=cv2.GaussianBlur(np.asarray(f).astype('f4'),(0,0),soft)
        return M
    def skin(s): return (s.wr>.30)&(s.o[...,0]>60)
    def wipe(s,*R):
        """take old writing off the cloth"""
        M=(s.r(*R)>.5).astype('u1'); k=4; sm=lambda a:cv2.resize(a,(s.w//k,s.h//k),interpolation=cv2.INTER_AREA); a=cv2.inpaint(sm(s.o).clip(0,255).astype('u1'),cv2.dilate(cv2.resize(M,(s.w//k,s.h//k),interpolation=cv2.INTER_NEAREST),np.ones((3,3),'u1')),5,cv2.INPAINT_TELEA); a=cv2.GaussianBlur(cv2.resize(a,(s.w,s.h),interpolation=cv2.INTER_CUBIC).astype('f4'),(0,0),4); m=cv2.GaussianBlur(M.astype('f4'),(0,0),3)[...,None]; s.o=s.o*(1-m)+a*m; s.a=s.a*(1-m)+a*m; s.lum=s.o@np.array([.3,.59,.11],'f4'); s.base=s.lum.copy(); s.sat=s.o.max(2)-s.o.min(2); s.wr=(s.o[...,0]-s.o[...,2])/(s.o.max(2)+12); return s
    def flat(s,*R,flip=0):
        """straighten the pattern guide inside each box: height from a plane fit, across = at right angles to it; needed where two sides share one picture"""
        for b in R:
            m=s.r(b)>.5; k=m&s.q['cov']; y,x=np.nonzero(k); z=s.q['pos'][...,2][k]; A=np.c_[x,y,np.ones(len(x))].astype('f8')
            for _ in range(4): c=np.linalg.lstsq(A,z,rcond=None)[0]; e=np.abs(A@c-z); g=e<=np.quantile(e,.85); A,z=A[g],z[g]
            c=list(c); lo,hi=sorted((abs(c[0]),abs(c[1]))); mx,my=A[:,0].mean(),A[:,1].mean(); c0=c[0]*mx+c[1]*my+c[2]
            if lo<.5*hi: c[int(abs(c[0])>abs(c[1]))]=0; c[2]=c0-c[0]*mx-c[1]*my
            y,x=np.nonzero(m); s.z=s.z.copy() ; s.c=s.c.copy(); s.z[m]=c[0]*x+c[1]*y+c[2]; cx,cy=(b[0]+b[2])/512*s.w,(b[1]+b[3])/1024*s.h; s.c[m]=-c[1]*(x-cx)+c[0]*(y-cy)
        return s
    def part(s,*P): return np.isin(s.q['prt'],P)
    def dye(s,M,c,k=1.,amb=14,lo=.42,hi=1.6,wv=.025):
        """new cloth colour (c: one colour or a picture-sized array); the folds stay"""
        m=M>.5
        if not m.any(): print(s.m,'empty mask',c if not hasattr(c,'shape') else ''); return s
        L=s.base; m2=m&s.q['cov']; md=np.median(L[m2] if m2.any() else L[m]); g=((L+amb)/(md+amb))**k; g=g.clip(lo,hi)*(1+wv*s.weave); C=np.asarray(c,'f4'); C=C if C.ndim==3 else np.broadcast_to(C,s.a.shape); t=C*g[...,None]; hl=(g-1.15).clip(0)[...,None]*38; s.a=s.a*(1-M[...,None])+(t+hl)*M[...,None]; return s
    def put(s,im,side,cz,w,cx=0.,M=None,parts=None,al=.96,nmin=.12,sh=.8,rot=0):
        """print a picture; side F B R L, cz = height of its centre in metres, w = width in metres"""
        if rot: im=im.rotate(rot,Image.BICUBIC,expand=True)
        a=np.array(im.convert('RGBA')).astype('f4'); h_=w*a.shape[0]/a.shape[1]; n={'F':s.ny,'B':-s.ny,'R':s.nx,'L':-s.nx}[side]; u={'F':-s.x,'B':s.x,'R':s.y,'L':-s.y}[side]; U=(u-cx)/w+.5; V=(cz-s.q['pos'][...,2])/h_+.5
        P=parts or (('chest','spine','pelvis','belly','Rclav','Lclav','neck','Rthigh','Lthigh') if side in 'FB' else (side+'uarm',side+'clav',side+'farm')); ok=(n>nmin)&(U>0)&(U<1)&(V>0)&(V<1)&s.q['near']&s.part(*P)
        # match the print's size to the texture so thin lines stay clean
        px=max(1,np.sqrt(ok.sum())); k=a.shape[1]*a.shape[0]; f=np.sqrt(k)/px
        if f>1.5: a=cv2.GaussianBlur(np.dstack([a[...,:3]*a[...,3:]/255,a[...,3]]),(0,0),f*.35); a[...,:3]/=np.maximum(a[...,3:]/255,1e-3)
        t=cv2.remap(a,(U*a.shape[1]-.5).astype('f4'),(V*a.shape[0]-.5).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); A=t[...,3:]/255*ok[...,None]*al
        if M is not None: A=A*M[...,None]
        s.prints=getattr(s,'prints',[])+[(side,float(A.mean()*1e3))]; m=A[...,0]>.4
        if not m.any(): print(s.m,'print missed',side,cz); return s
        L=s.base; g=((L+25)/(np.median(L[m])+25)).clip(.6,1.3)[...,None]**sh*(1+.02*s.weave[...,None]); s.a=s.a*(1-A)+t[...,:3].clip(0,255)*g*A; return s
    def uvput(s,im,x0,y0,x1,y1,al=.96,M=None,flip=None):
        """print straight on the texture sheet, box in 256 x 512 units"""
        if flip is not None: im=im.transpose(flip)
        X0,Y0,X1,Y1=[int(v) for v in(x0*s.w/256,y0*s.h/512,x1*s.w/256,y1*s.h/512)]; t=np.array(im.convert('RGBA').resize((X1-X0,Y1-Y0),Image.LANCZOS)).astype('f4'); A=t[...,3:]/255*al;
        if M is not None: A=A*M[Y0:Y1,X0:X1,None]
        L=s.base[Y0:Y1,X0:X1]; g=((L+25)/(np.median(L)+25)).clip(.6,1.3)[...,None]**.8; s.a[Y0:Y1,X0:X1]=s.a[Y0:Y1,X0:X1]*(1-A)+t[...,:3]*g*A; return s
    # ---- patterns: each gives a picture-sized colour array
    def two(s,a,b,t): t=t[...,None]; return np.asarray(a,'f4')*(1-t)+np.asarray(b,'f4')*t
    def lin(s,v,per,wd,soft=.0016):
        """lines every per metres, wd wide, smooth edges: 0..1"""
        d=np.abs((v/per)%1-.5)*per; return ((wd/2-d)/soft+.5).clip(0,1).astype('f4')
    def hstr(s,a,b,per=.09,wd=.045,off=0): return s.two(a,b,s.lin(s.z+off,per,wd))
    def vstr(s,a,b,per=.035,wd=.003): return s.two(a,b,s.lin(s.c,per,wd,.0016))
    def plaid(s,a,b,c,per=.12):
        P=s.two(a,b,.5*s.lin(s.c,per,per*.45)+.5*s.lin(s.z,per,per*.45)); return P*(1-.8*np.maximum(s.lin(s.c+per*.5,per,.006),s.lin(s.z+per*.5,per,.006))[...,None])+np.asarray(c,'f4')*.8*np.maximum(s.lin(s.c+per*.5,per,.006),s.lin(s.z+per*.5,per,.006))[...,None]
    def hexa(s,a,b,R=.03,line=.005,fade=None):
        u,v=s.c/R,s.z/R; r3=np.sqrt(3); p=np.stack([u,v],-1); rr=np.array([r3,3.]); A=(p+rr/2)%rr-rr/2; B=(p)%rr-rr/2; g=np.where(((A**2).sum(-1)<(B**2).sum(-1))[...,None],A,B); g=np.abs(g); d=np.maximum(g[...,0],g[...,0]*.5+g[...,1]*r3/2); e=r3/2-d; t=((line/2/R-e)/(.0018/R)+.5).clip(0,1); t=t*(1 if fade is None else fade); return s.two(a,b,t.astype('f4'))
    def camo(s,C,cell=.016,big=.11,seed=3,bias=None):
        """digital camouflage that runs on over the seams"""
        r=np.random.default_rng(seed); g=r.random((48,48,48)).astype('f4'); P=np.stack([s.c+1.2,np.full_like(s.c,1.2),s.z+.3],-1); Q=np.floor(P/cell)*cell; v=0
        for sc,w in((big,1.),(big/2.3,.55),(big/5,.25)):
            q=Q/sc+sc*37; i=np.floor(q).astype(int); f=(q-i).astype('f4'); f=f*f*(3-2*f); t=0
            for dx in(0,1):
                for dy in(0,1):
                    for dz in(0,1): t=t+g[(i[...,0]+dx)%48,(i[...,1]+dy)%48,(i[...,2]+dz)%48]*(f[...,0] if dx else 1-f[...,0])*(f[...,1] if dy else 1-f[...,1])*(f[...,2] if dz else 1-f[...,2])
            v=v+w*t
        n=s.q['near']; e=np.quantile(v[n],bias or np.linspace(0,1,len(C)+1)[1:-1]); k=np.digitize(v,e); return np.array(C,'f4')[k]
    def leo(s,a,b,c,cell=.05):
        r=np.random.default_rng(5); g=r.random((64,64,2)); u,v=s.c/cell,s.z/cell; i,j=np.floor(u).astype(int),np.floor(v).astype(int); D=np.full(u.shape,9.)
        for di in(-1,0,1):
            for dj in(-1,0,1):
                o=g[(i+di)%64,(j+dj)%64]; dx,dy=u-(i+di+.2+.6*o[...,0]),v-(j+dj+.2+.6*o[...,1]); ang=np.arctan2(dy,dx); D=np.minimum(D,np.hypot(dx,dy)*(1+.16*np.sin(3*ang+9*o[...,0])))
        C=s.two(a,c,(D<.36).astype('f4')); ring=((D>.22)&(D<.37)).astype('f4'); ring*=np.sin(5*np.arctan2(v%1-.5,u%1-.5))>-.55; return s.two(C,b,cv2.GaussianBlur(ring,(0,0),.7))
    def tile(s,im,per,base,jit=1,size=.75,al=1.,seed=1):
        """small pictures scattered over the cloth"""
        a=np.array(im.convert('RGBA')).astype('f4'); u,v=s.c/per,s.z/per; j=np.floor(v).astype(int); u=u+.5*(j%2); i=np.floor(u).astype(int); U=((u-i)-.5)/size+.5; V=.5-((v-j)-.5)/size; t=cv2.remap(cv2.GaussianBlur(a,(0,0),a.shape[0]/60),(U*a.shape[1]).astype('f4'),(V*a.shape[0]).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); A=t[...,3:]/255*al; return np.broadcast_to(np.asarray(base,'f4'),s.a.shape)*(1-A)+t[...,:3]*A
    def hue(s,M,f):
        """change one cloth's hue but keep its print (bandanas): f(hsv) in place"""
        h=cv2.cvtColor((s.o.clip(0,255)/255).astype('f4'),cv2.COLOR_RGB2HSV); h=f(h.copy()); t=cv2.cvtColor(h,cv2.COLOR_HSV2RGB)*255; s.a=s.a*(1-M[...,None])+t*M[...,None]; return s
    def save(s): Image.fromarray(s.a.clip(0,255).astype('u1')).save(f'new/{s.m}__{s.n}.png'); return s
