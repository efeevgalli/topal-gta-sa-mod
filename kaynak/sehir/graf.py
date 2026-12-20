# -*- coding: utf-8 -*-
"""hand styles, pieces, shutters and murals"""
from kit import *
E=dict(T=[[(0,.10),(.5,.03),(1.02,0)],[(.52,.02),(.46,.5),(.50,1)]],O=[[(.55,0),(.08,.30),(.10,.84),(.48,1),(.94,.72),(.92,.22),(.50,-.02)]],P=[[(.12,.02),(.08,.5),(.14,1.02)],[(.02,.10),(.55,0),(.96,.22),(.80,.50),(.12,.60)]],A=[[(0,1.02),(.24,.5),(.50,0),(.74,.5),(.98,1)],[(.10,.66),(.94,.56)]],L=[[(.16,0),(.10,.5),(.08,.94),(.55,1),(1.0,.86)]],S=[[(.92,.10),(.42,0),(.06,.26),(.50,.48),(.94,.70),(.60,1),(.02,.92)]],I=[[(.5,0),(.46,1)]],F=[[(.10,.02),(.10,1.04)],[(.02,.06),(.98,0)],[(.06,.48),(.76,.44)]],E=[[(.92,.02),(.14,.08),(.08,.50),(.12,.94),(1,.92)],[(.06,.48),(.78,.46)]],G=[[(.92,.12),(.44,0),(.04,.40),(.20,.94),(.84,.94),(.92,.56),(.50,.56)]],R=[[(.12,.02),(.10,1.02)],[(.02,.08),(.6,0),(.94,.24),(.72,.48),(.12,.54)],[(.36,.54),(1,1.04)]],V=[[(0,0),(.46,1),(1,-.02)]],K=[[(.10,0),(.12,1)],[(.94,0),(.14,.52),(1,1.02)]],M=[[(0,1.02),(.12,0),(.50,.62),(.88,0),(1,1.02)]],H=[[(.08,0),(.10,1.02)],[(.92,-.02),(.90,1)],[(.04,.54),(.98,.46)]],N=[[(.06,1.02),(.10,0),(.90,1),(.94,-.02)]],Y=[[(0,0),(.46,.46),(1,-.02)],[(.48,.46),(.44,1.04)]],B=[[(.12,0),(.10,1)],[(.02,.04),(.80,.08),(.80,.38),(.16,.48)],[(.16,.48),(.98,.60),(.86,.96),(.02,1)]],D=[[(.12,0),(.10,1)],[(0,.04),(.80,.14),(.96,.56),(.72,.94),(0,1)]],U=[[(.06,0),(.06,.70),(.40,1),(.86,.80),(.94,0)]],C=[[(.94,.14),(.46,0),(.06,.42),(.24,.96),(.98,.88)]],X=[[(0,0),(1,1)],[(1,0),(0,1)]],Z=[[(0,.06),(.96,0),(.06,.96),(1.02,.94)]])
E.update({'1':[[(.2,.16),(.6,0),(.56,1)]],'7':[[(0,.06),(1,0),(.40,1.04)]],'8':[[(.5,0),(.06,.22),(.92,.74),(.5,1),(.06,.74),(.90,.22),(.5,0)]],'3':[[(.06,.04),(.86,.06),(.36,.44),(.94,.64),(.60,1),(.02,.92)]],'4':[[(.62,0),(.02,.66),(1,.62)],[(.74,.30),(.70,1.04)]],'-':[[(0,.52),(1,.48)]],'?':[[(.06,.22),(.46,0),(.92,.24),(.52,.52),(.48,.72)],[(.47,.96),(.48,.98)]],'!':[[(.5,0),(.48,.70)],[(.47,.96),(.48,.98)]],'*':[[(.5,.1),(.5,.9)],[(.05,.28),(.95,.72)],[(.95,.28),(.05,.72)]]})
WI={'I':.30,'1':.5,'M':1.25,'!':.25,'-':1.2}
def curve(P,k,n=14):
    """k=0 straight corners, k=1 round"""
    P=np.array(P,'f4')
    if len(P)<3: return np.array([P[0]+(P[-1]-P[0])*t for t in np.linspace(0,1,n*2)])
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False): c=.5*((2*Q[i])+(-Q[i-1]+Q[i+1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(-Q[i-1]+3*Q[i]-3*Q[i+1]+Q[i+2])*t**3); o.append(c*k+(Q[i]*(1-t)+Q[i+1]*t)*(1-k))
    return np.array(o+[P[-1]])
def handmask(wh,s,w,seed=1,k=.45,drip=4,blur=.10,slant=.12,bounce=.07,gap=.20,chisel=0):
    """a spray-can hand style: strokes, soft edge, dust, drips"""
    W,Hh=wh; r=np.random.default_rng(seed); ws=[WI.get(c,.82) if c!=' ' else .45 for c in s]; tot=sum(ws)+gap*(len(s)-1); m=w*1.4; sx=(W-2*m-slant*Hh*.5)/tot; hh=Hh-2*m; im=np.zeros((Hh,W),np.uint8); x=m; ends=[]
    for c,wi in zip(s,ws):
        if c!=' ':
            dy=r.uniform(-bounce,bounce)*hh; sc=1+r.uniform(-.06,.10)
            for P in E[c]:
                q=curve(P,k); q=q+np.cumsum(r.normal(0,.0035,q.shape),0); X=x+q[:,0]*wi*sx+(1-q[:,1])*hh*slant*.5; Y=m+q[:,1]*hh*sc*.94+dy+.03*hh; t=np.linspace(0,1,len(q)); ww=w*(.86+.22*np.sin(np.pi*t)+r.uniform(-.05,.05))
                for xa,ya,xb,yb,w1 in zip(X[:-1],Y[:-1],X[1:],Y[1:],ww):
                    if chisel: v=np.array([-.42,.36])*w1; cv2.fillConvexPoly(im,cv2.convexHull(np.array([[xa+v[0],ya+v[1]],[xa-v[0],ya-v[1]],[xb+v[0],yb+v[1]],[xb-v[0],yb-v[1]]],'f4')).astype(int),255)
                    cv2.line(im,(int(xa),int(ya)),(int(xb),int(yb)),255,max(1,int(w1*(.45 if chisel else 1))),cv2.LINE_AA)
                i=len(X)//2; ends+=[(X[-1],Y[-1]),(X[i],Y[i])]
        x+=(wi+gap)*sx
    for j in r.permutation(len(ends))[:drip]:
        X,Y=ends[j]; l=r.uniform(.10,.34)*hh; e=(int(X),int(min(Hh-4,Y+l))); cv2.line(im,(int(X),int(Y)),e,255,max(2,int(w*.20)),cv2.LINE_AA); cv2.circle(im,e,max(2,int(w*.16)),255,-1,cv2.LINE_AA)
    f=im.astype('f4'); g=cv2.GaussianBlur(f,(0,0),max(.6,w*blur)); fog=cv2.GaussianBlur(f,(0,0),w*.5)/255; g=np.maximum(g,(r.random(f.shape)<fog*.10)*150.*(fog>.02)); return Image.fromarray(g.clip(0,255).astype('u1'))
def hand(im,box,s,c,w,seed=1,op=1.,**k):
    x0,y0,x1,y1=[int(v) for v in box]; m=handmask((x1-x0,y1-y0),s,w,seed,**k).point(lambda v:int(v*op)); q=new(*m.size,c) if c!='cv' else grad(m.size,CYAN,VIO)
    if im.mode=='RGBA': L=Image.new('RGBA',im.size); q=q.convert('RGBA'); q.putalpha(m); L.paste(q,(x0,y0)); im.alpha_composite(L)
    else: im.paste(q,(x0,y0),m)
LET=dict(T=[(0,.02),(1.04,-.04),(1.0,.30),(.70,.31),(.78,1.06),(.36,.98),(.33,.33),(-.06,.36)],O=[(.50,-.04),(.98,.14),(1.06,.62),(.72,1.04),(.20,.98),(-.06,.52),(.08,.12)],P=[(0,.02),(.78,-.05),(1.06,.26),(.90,.62),(.44,.66),(.48,1.08),(.02,1.0)],A=[(.30,-.04),(.74,0),(1.10,1.02),(.70,1.06),(.62,.82),(.40,.82),(.32,1.02),(-.10,1.0)],L=[(.02,-.02),(.42,.02),(.40,.64),(1.04,.60),(1.10,1.02),(-.04,1.06)])
HOLE=dict(O=[(.42,.32),(.62,.34),(.64,.66),(.40,.68)],P=[(.40,.22),(.66,.24),(.64,.44),(.42,.44)],A=[(.46,.34),(.58,.34),(.62,.58),(.42,.58)])
def shift(a,x,y): b=np.zeros_like(a); h,w=a.shape; b[y:,x:]=a[:h-y,:w-x]; return b
def piece(W,Hh,fill=(CYAN,VIO),out=INK,glow=WH,seed=1,arrow=False,deep=(60,16,110),pad=.16,s='TOPAL',shine=True):
    """a full colour piece: interlocked block letters, extrusion, outline, glow line, highlights"""
    r=np.random.default_rng(seed); im=Image.new('RGBA',(W,Hh)); p=pad*Hh; n=len(s); lw=(W-2*p-.1*Hh)/(n-.12*(n-1)); bs=[]; L=Image.fromarray
    for i,c in enumerate(s):
        m=np.zeros((Hh,W),np.uint8); a=np.radians(r.uniform(-7,7)+(-5 if i<n/2 else 5)); sc=1.02+.10*np.cos((i-(n-1)/2)*1.3)+r.uniform(-.04,.04); cx=p+lw*(.5+.88*i); cy=Hh*.47+r.uniform(-.02,.02)*Hh; M=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]); tr=lambda P,rnd:((curve(P+[P[0]],rnd,10)-.5)*np.array([lw*1.04,(Hh-2*p)*sc])@M+np.array([cx,cy])).astype(int)
        cv2.fillPoly(m,[tr(LET[c],.55)],255,cv2.LINE_AA); c in HOLE and cv2.fillPoly(m,[tr(HOLE[c],.3)],0,cv2.LINE_AA); bs.append(m)
    o=int(Hh*.022); dx,dy=int(Hh*.055),int(Hh*.075); order=sorted(range(n),key=lambda i:(i%2==0,i)); allm=np.maximum.reduce(bs)
    if arrow:
        A=np.zeros_like(allm)
        for sg,x0,y0 in((-1,p+lw*.1,Hh*.70),(1,W-p-lw*.15,Hh*.30)): v=-sg; e=np.array([x0+sg*lw*.40,y0+v*.15*Hh]); cv2.polylines(A,[np.array([(x0,y0),(x0+sg*lw*.28,y0),e],int)],False,255,int(Hh*.075),cv2.LINE_AA); cv2.fillPoly(A,[np.array([e+[-.11*Hh,0],e+[.11*Hh,0],e+[sg*.03*Hh,v*.13*Hh]],int)],255,cv2.LINE_AA)
        bs.append(A); order=[n]+order; allm=np.maximum(allm,A)
    ext=np.zeros_like(allm); q=cv2.dilate(allm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*o+1,)*2))
    for t in np.linspace(0,1,26): ext=np.maximum(ext,shift(q,int(dx*t),int(dy*t)))
    g=L(ext); col=lambda c:Image.new('RGBA',(W,Hh),tuple(c)+(255,)); im.paste(col(glow),(0,0),grow(g,int(o*1.5))); im.paste(col(out),(0,0),grow(g,max(2,o//3))); im.paste(col(deep),(0,0),L(cv2.erode(ext,np.ones((max(2,o//2),)*2,np.uint8)))); rr=np.random.default_rng(seed+7)
    y=np.linspace(0,1,Hh)[:,None,None]; G=(np.array(grad((W,Hh),*fill)).astype('f4')*(1.12-.34*y)).copy()
    for i in range(70): cx,cy,z=rr.uniform(0,W),rr.uniform(0,Hh),rr.uniform(.01,.05)*Hh; c=G[min(Hh-1,int(cy)),min(W-1,int(cx))]*rr.choice([.80,1.22]); cv2.circle(G,(int(cx),int(cy)),int(z),[float(v) for v in c],-1,cv2.LINE_AA)
    G=Image.fromarray(G.clip(0,255).astype('u1')).convert('RGBA')
    for i in order:
        m=L(bs[i]); im.paste(col(out),(0,0),grow(m,o)); im.paste(G,(0,0),m); e=ImageChops.subtract(m,ImageChops.offset(m,int(o*.75),int(o*.9)))
        if shine: im.paste(col(WH),(0,0),e.point(lambda v:int(v*.85)))
    d=ImageDraw.Draw(im)
    if shine:
        for x,y,z in((.20,.20,.07),(.63,.15,.05),(.86,.26,.06)): x,y,z=x*W,y*Hh,z*Hh; k=z*.14; d.polygon([(x-z,y),(x-k,y-k),(x,y-z),(x+k,y-k),(x+z,y),(x+k,y+k),(x,y+z),(x-k,y+k)],fill=WH+(255,))
    return im
def spray(im,k=1.,seed=1):
    """paint on a wall: grain and slight transparency"""
    a=np.array(im).astype('f4'); h,w=a.shape[:2]; n=noise(w,h,60,seed,3); a[...,:3]*=(1+.05*k*n)[...,None]; a[...,3]*=np.clip(1-.10*k*np.clip(n,0,2),0,1); return Image.fromarray(a.clip(0,255).astype('u1'))
@tex('grove',256,256,True)
def grove():
    im=Image.new('RGBA',(1024,1024)); m=Image.new('L',im.size)
    for b,s,w,sd in(((10,40,1014,480),'TOPAL',58,3),((330,470,690,680),'ST',46,5),((120,660,930,1000),'4LIFE',54,8)): q=handmask((b[2]-b[0],b[3]-b[1]),s,w,sd,drip=2); m.paste(ImageChops.lighter(q,m.crop(b)),b[:2])
    d=ImageDraw.Draw(m); [d.line([(x0,585),(x1,570)],fill=255,width=44) for x0,x1 in((70,300),(710,950))]
    im.paste((206,210,228,255),(0,0,1024,1024),grow(m.point(lambda v:255 if v>170 else 0).filter(ImageFilter.MedianFilter(9)),15).filter(ImageFilter.GaussianBlur(3))); im.paste(grad((1024,1024),(22,170,204),(122,38,190)).convert('RGBA'),(0,0),m); im.putalpha(im.getchannel('A').point(lambda v:int(v*.80))); return im
K=(16,14,18)
def black(cells):
    """the 2x2 wall-tag sheets: every cell keeps its place and its black paint"""
    im=Image.new('RGBA',(2048,1024))
    for i,f in enumerate(cells): z=Image.new('RGBA',(1024,512)); f(z); im.paste(z,(i%2*1024,i//2*512))
    a=np.array(im); a[...,:3]=K; return Image.fromarray(a)
def ch(s,w=30,sd=1,**k): return lambda z:hand(z,(16,16,1008,496),s,K,w,seed=sd,op=.92,**k)
def two(a,b,w=24,sd=1): return lambda z:(hand(z,(30,16,994,262),a,K,w,seed=sd,op=.92),hand(z,(80,256,944,500),b,K,w,seed=sd+3,op=.92))
def block(s,f='SHOWG.TTF'):
    def q(z):
        L=Image.new('RGBA',z.size); T(L,(46,50,978,462),s,f,c=WH,st=(16,K),sh=(16,14,K),sq=9); a=np.array(L).astype('f4'); g=a[...,:3].mean(2); o=np.zeros_like(a); o[...,:3]=K; o[...,3]=a[...,3]*.92*np.clip(1-(g-16)/200,0,1); z.alpha_composite(Image.fromarray(o.astype('u1')))
    return q
def goth(s,t=None):
    def q(z): T(z,(40,60,984,330 if t else 450),s,'OLDENGL.TTF',c=K,sq=1.5,a=232); t and hand(z,(250,330,774,490),t,K,16,seed=9,op=.92)
    return q
def full(*parts):
    """parts = (box in a 2048x1024 sheet, painter working on its own canvas)"""
    def q():
        im=Image.new('RGBA',(2048,1024))
        for (x0,y0,x1,y1),f in parts: z=Image.new('RGBA',(x1-x0,y1-y0)); f(z); im.paste(z,(x0,y0))
        a=np.array(im); a[...,:3]=K; return Image.fromarray(a)
    return q
def fh(s,w,sd,**k): return lambda z:hand(z,(8,8,z.width-8,z.height-8),s,K,w,seed=sd,op=.92,**k)
def fb(s,f='SHOWG.TTF'):
    def q(z):
        L=Image.new('RGBA',z.size); T(L,(36,36,z.width-40,z.height-40),s,f,c=WH,st=(16,K),sh=(14,12,K),sq=9); a=np.array(L).astype('f4'); g=a[...,:3].mean(2); o=np.zeros_like(a); o[...,:3]=K; o[...,3]=a[...,3]*.92*np.clip(1-(g-16)/200,0,1); z.alpha_composite(Image.fromarray(o.astype('u1')))
    return q
def fg(s): return lambda z:T(z,(16,16,z.width-16,z.height-16),s,'OLDENGL.TTF',c=K,sq=1.8,a=232)
def stack(s,w,sd):
    """letters one above the other; the game turns this cell a quarter"""
    def q(z):
        p=Image.new('RGBA',(z.height,z.width)); h=p.height//len(s)
        for i,c in enumerate(s): hand(p,(90,i*h+2,p.width-90,(i+1)*h-2),c,K,w,seed=sd+i,op=.92,drip=1,bounce=0)
        z.paste(p.rotate(ROT,expand=True),(0,0))
    return q
ROT=-90
tex('ganggraf01_la',512,256,True)(full(((0,0,870,512),fb('TOPAL')),((1030,0,2048,256),fh('BALLAS',24,4)),((1060,256,2018,512),fh('X187X',24,7)),((0,520,2048,1024),fh('TOPAL BLVD',36,6))))
tex('ganggraf02_la',512,256,True)(lambda:black([two('FAMILI','4LIFE',26,11),two('TOPAL','3434',26,13),ch('BALLAS',30,15,chisel=1),two('TOPAL','KILO',24,17)]))
tex('ganggraf03_la',512,256,True)(full(((10,20,1010,500),fg('Topal')),((1034,10,1896,500),fb('OGF')),((60,524,1990,690),fh('SEVILLE BLVD',18,9)),((10,712,2038,1018),fb('FAMILIES','ROCKEB.TTF'))))
tex('ganggraf04_la',512,256,True)(full(((10,8,1010,504),fb('TOPAL')),((1040,16,2032,376),fg('Topal 4 Life')),((1200,388,1880,504),fh('GROVE ST',13,9)),((10,520,1010,1016),fh('GROVE',36,25)),((1030,518,2040,1018),stack('TOPAL',26,27))))
tex('cleargraf01_la',1024,512,True)(lambda:spray(piece(2048,1024,seed=3),1,4))
tex('cleargraf02_la',1024,512,True)(lambda:spray(piece(2048,1024,fill=((250,180,60),(236,60,120)),glow=(250,240,210),deep=(90,16,60),seed=8),1,6))
# ---- shutters: the metal stays, the paint is new
def metal(n):
    """the original shutter with the old scribbles taken off: each row of the metal back to its own middle tone"""
    g=np.array(Image.open(f'{H}/orig/{n}.png').convert('RGB')).astype('f4'); w=256; o=g.copy()
    for x0 in range(0,w,32): b=g[:,max(0,x0-24):x0+56]; o[:,x0:x0+32]=np.percentile(b,68,1,keepdims=True)*.6+np.median(b,1,keepdims=True)*.4
    o=cv2.GaussianBlur(o,(0,0),sigmaX=14,sigmaY=.5); o=cv2.GaussianBlur(o,(0,0),sigmaX=.5,sigmaY=1.5)*.6+o*.4; o+=np.clip(g-cv2.GaussianBlur(g,(0,0),3),-9,9)*.5
    for x in {'shutter01la':(102,161),'shutter02la':(96,159),'shutter03la':(98,158)}[n]: o[:,x-2:x+3]*=.6
    if n!='shutter01la': k=slice(60,134) if n=='shutter02la' else slice(50,102); o[k]=g[k]*.75+o[k]*.25
    return Image.fromarray(o.clip(0,255).astype('u1')).resize((1024,1024),Image.BICUBIC)
BLK=(24,20,30)
def s1(): im=metal('shutter01la'); p=spray(piece(1100,560,seed=5),1.6,3); im.paste(p,(-38,420),p); hand(im,(40,60,420,250),'TOPAL',BLK,16,seed=2,op=.85); hand(im,(560,70,980,300),'4LIFE',(190,30,110),20,seed=7,op=.85); hand(im,(440,300,620,420),'34',BLK,14,seed=12,op=.8); return wear(im,.5,4,edge=.4)
def s2(): im=metal('shutter02la'); hand(im,(30,40,500,230),'GANTON',BLK,18,seed=3,op=.85); hand(im,(560,30,1000,220),'TOPAL',(30,70,190),22,seed=6,op=.85); hand(im,(40,560,990,960),'TOPAL','cv',52,seed=9,op=.95,drip=8); hand(im,(330,480,700,590),'SAN AN',BLK,12,seed=5,op=.8); return wear(im,.5,5,edge=.4)
def s3(): im=metal('shutter03la'); p=spray(piece(1080,620,fill=((244,170,60),(214,60,130)),deep=(80,20,50),seed=11),1.6,8); im.paste(p,(-28,390),p); hand(im,(60,40,470,180),'TOPAL',BLK,16,seed=4,op=.85); hand(im,(540,40,960,180),'34 LS',BLK,16,seed=8,op=.85); return wear(im,.5,6,edge=.4)
tex('shutter01la',512,512)(s1); tex('shutter02la',512,512)(s2); tex('shutter03la',512,512)(s3)
# ---- murals, drawn at the shape they have in the street
def toned(im,a,b): g=np.array(im.convert('L')).astype('f4')[...,None]/255; return Image.fromarray((np.array(a)*(1-g)+np.array(b)*g).clip(0,255).astype('u1'))
def brick(im,k=.10,seed=1,c=34):
    h,w=im.height,im.width; y,x=np.mgrid[0:h,0:w]; r=y//c; m=((y%c)<3)|(((x+(r%2)*c)%(2*c))<3); a=np.array(im).astype('f4'); a*=np.where(m,1-k*1.6,1)[...,None]; b=np.random.default_rng(seed).normal(1,k*.45,(h//c+1,w//(2*c)+2)); a*=b[r,(x+(r%2)*c)//(2*c)][...,None]; return Image.fromarray(a.clip(0,255).astype('u1'))
def m3():
    W,h=2800,900; im=backdrop('city',(224,214,196),(120,108,96),5,1500).resize((W,int(W*9/16))).crop((0,500,W,1400)); d=ImageDraw.Draw(im); d.ellipse([900,-120,1900,880],fill=(236,228,212)); fig(im,'hood',540,900,720); fig(im,'face_t',1420,900,880); fig(im,'nrg',2330,900,600); im=toned(im,(26,20,16),(232,216,188)); T(im,(1850,20,2740,290),'Topal','OLDENGL.TTF',c=(240,228,204),st=(12,(30,22,18)),sh=(8,10,(30,22,18))); T(im,(60,30,860,160),'Mahallenin Abisi','FRSCRIPT.TTF',c=(240,228,204),st=(6,(30,22,18))); return brick(im,.09,2)
def m4():
    W,h=2560,900; im=new(W,h,(206,178,148)); a=np.array(im).astype('f4')*(1+.04*noise(W,h,9,3)[...,None]); im=Image.fromarray(a.clip(0,255).astype('u1')); d=ImageDraw.Draw(im); T(im,(560,24,1960,225),'KASAP TOPAL','ROCKEB.TTF',c=(150,28,30),st=(8,(246,232,206)),sh=(8,8,(90,40,30)))
    cx,cy=240,640; br=(112,66,40)
    for s in(-1,1): P=[tuple(p) for p in curve([(cx+s*100,cy-190),(cx+s*165,cy-215),(cx+s*170,cy-330)],1)]; d.line(P,fill=INK,width=74,joint='curve'); d.line(P,fill=(240,226,190),width=50,joint='curve'); d.ellipse([cx+s*165-75,cy-180,cx+s*165+75,cy-80],fill=INK); d.ellipse([cx+s*165-62,cy-168,cx+s*165+62,cy-92],fill=br)
    for g,c in((1.06,INK),(1,br)): d.polygon([tuple(p) for p in curve([(cx-165*g,cy-200*g),(cx+165*g,cy-200*g),(cx+130*g,cy+60),(cx+110*g,cy+220*g),(cx,cy+270*g),(cx-110*g,cy+220*g),(cx-130*g,cy+60),(cx-165*g,cy-200*g)],.8)],fill=c)
    d.ellipse([cx-125,cy+90,cx+125,cy+262],fill=(222,178,150),outline=INK,width=9); d.arc([cx-40,cy+200,cx+40,cy+300],0,360,fill=(220,180,60),width=15)
    for s in(-1,1): d.ellipse([cx+s*55-22,cy+150,cx+s*55+22,cy+200],fill=INK); d.ellipse([cx+s*88-34,cy-90,cx+s*88+34,cy-30],fill=WH,outline=INK,width=7); d.ellipse([cx+s*80-15,cy-76,cx+s*80+15,cy-42],fill=INK)
    R(im,(510,290,945,870),(248,236,206),26,INK,10)
    for i,(a,b) in enumerate((('Kıyma','3$'),('Pirzola','5$'),('Sucuk','4$'),('Pastırma','6$'),('Köfte','2$'))): T(im,(535,312+i*110,800,395+i*110),a,'COOPBL.TTF',c=(60,28,24),al='l',sq=1.1); T(im,(820,312+i*110,925,395+i*110),b,'COOPBL.TTF',c=(178,24,34),al='r',sq=1.1)
    for k,x in enumerate((1040,1150,1260,1370)): d.line([(x,355),(x,430)],fill=INK,width=9); d.arc([x-64,400,x+64,800],-70,250,fill=INK,width=56); d.arc([x-58,406,x+58,794],-70,250,fill=(150,44,30),width=42); d.arc([x-50,416,x+46,780],110,220,fill=(214,110,80),width=9)
    d.line([(980,355),(1430,355)],fill=INK,width=16); d.ellipse([1560,345,2180,965],fill=(70,150,120)); fig(im,'sign_t',1870,900,535,sh=(12,10,INK)); return brick(im,.05,4)
def m5():
    W,h=3000,800; im=backdrop('city',(250,150,120),(96,36,120),7,1300).resize((W,int(W*9/16))).crop((0,330,W,1130)); d=ImageDraw.Draw(im); rays(im,1500,700,40,(255,196,130),60); d.ellipse([1130,30,1870,770],fill=(255,214,150)); fig(im,'hood',480,800,700); fig(im,dogpic(),1500,800,760,halo=(10,INK)); fig(im,'bmx',2520,790,740); T(im,(800,40,1170,220),'topal','gta',c=WH,st=(12,INK)); T(im,(1830,40,2200,220),'topal','gta',c=WH,st=(12,INK)); return brick(im,.08,5)
def m6():
    W,h=2300,1020; im=backdrop('palms',(255,190,110),(206,60,130),3,1380).resize((W,int(W*9/16))).crop((0,220,W,1240)); d=ImageDraw.Draw(im); d.rectangle([0,800,W,h],fill=(54,20,74)); d.rectangle([0,905,W,917],fill=(255,206,96)); fig(im,'lean',1250,980,880); p=piece(1150,480,seed=17); im.paste(p,(0,10),p); return brick(im,.08,6)
def m7():
    W,h=1560,1024; im=Image.new('RGBA',(W,h)); d=ImageDraw.Draw(im); cx=780
    for i in range(28): t=np.radians(-90+(i-13.5)*9); r=610 if i%2 else 520; P=lambda q,e:(cx+q*np.cos(t+e),640+q*np.sin(t+e)); d.polygon([P(200,-.03),P(200,.03),P(r,.052),P(r,-.052)],fill=(250,190,70,255) if i%2 else (236,96,120,255))
    d.ellipse([cx-400,240,cx+400,1040],fill=INK+(255,)); m=Image.new('L',(W,h)); ImageDraw.Draw(m).ellipse([cx-384,256,cx+384,1024],fill=255); im.paste(grad((W,h),CYAN,VIO).convert('RGBA'),(0,0),m); fig(im,'sign_t',cx,900,860); R(im,(170,800,W-170,1000),(120,34,196),40,INK,12); T(im,(230,825,W-230,975),'Topal','OLDENGL.TTF',c=WH,st=(8,INK),sq=1.6); return spray(im,1,7)
tex('mural03_la',1024,512,False,3.1)(lambda:wear(m3(),.9,40)); tex('mural04_la',1024,512,False,2.8)(lambda:wear(m4(),1.,41)); tex('mural05_la',1024,512,False,3.75)(lambda:wear(m5(),.9,42)); tex('mural06_la',1024,512,False,2.26)(lambda:wear(m6(),.8,43)); tex('mural07_la',512,512,True,1.52)(m7)
GRAF=['grove','ganggraf01_la','ganggraf02_la','ganggraf03_la','ganggraf04_la','cleargraf01_la','cleargraf02_la','shutter01la','shutter02la','shutter03la','mural03_la','mural04_la','mural05_la','mural06_la','mural07_la']
if __name__=='__main__': run(GRAF,H+'/s_graf.png',cols=4,cw=480,ch=340,bgc=(168,150,140))
